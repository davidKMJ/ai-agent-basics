from typing import List
from crewai.flow.flow import Flow, listen, start, router, and_, or_
from crewai import Agent
from crewai import LLM
from pydantic import BaseModel
from tools import web_search_tool

from seo_crew import SeoCrew
from virality_crew import ViralityCrew


# class MyFirstFlowState(BaseModel):
#     user_id: int = 1
#     is_admin: bool = False

# class MyFirstFlow(Flow[MyFirstFlowState]):

#     @start()
#     def first(self):
#         print(self.state.user_id)
#         print("Hello")

#     @listen(first)
#     def second(self):
#         self.state.user_id = 2
#         print("world")

#     @listen(first)
#     def thrid(self):
#         print("!")

#     @listen(and_(second, thrid))
#     def final(self):
#         print(":)")

#     @router(final)
#     def route(self):
#         if self.state.is_admin:
#             return "even"
#         else:
#             return "odd"

#     @listen("even")
#     def handle_even(self):
#         print("even")

#     @listen("odd")
#     def handle_odd(self):
#         print("odd")


class BlogPost(BaseModel):
    title: str
    subtitle: str
    content: str


class Tweet(BaseModel):
    content: str
    hashtags: str


class LinkedInPost(BaseModel):
    hook: str
    content: str
    call_to_action: str


class Score(BaseModel):
    score: int = 0
    reason: str = ""


class ContentPipelineState(BaseModel):

    # Inputs
    content_type: str = ""
    topic: str = ""

    # Internal
    max_length: int = 0
    score: Score | None = None
    research: str = ""

    # Content
    blog_post: BlogPost | None = None
    tweet: Tweet | None = None
    linkedin_post: LinkedInPost | None = None


class ContentPipelineFlow(Flow[ContentPipelineState]):

    @start()
    def init_content_pipeline(self):
        if self.state.content_type not in ["blog", "tweet", "linkedin"]:
            raise ValueError(f"Invalid content type: {self.state.content_type}")
        if self.state.topic == "":
            raise ValueError("Topic is required")

        if self.state.content_type == "blog":
            self.state.max_length = 800
        elif self.state.content_type == "tweet":
            self.state.max_length = 150
        elif self.state.content_type == "linkedin":
            self.state.max_length = 500

    @listen(init_content_pipeline)
    def conduct_research(self):

        researcher = Agent(
            role="Head Researcher",
            backstory="You're like a digital detective who loves digging up fascinating facts and insights. You have a knack for finding the good stuff that others miss.",
            goal=f"Find the most interesting and useful info about {self.state.topic}",
            tools=[web_search_tool],
        )

        self.state.research = researcher.kickoff(
            f"Find the most interesting and useful info about {self.state.topic}"
        )

    @router(conduct_research)
    def conduct_research_router(self):
        content_type = self.state.content_type

        if content_type == "blog":
            return "write_blog"
        elif content_type == "tweet":
            return "write_tweet"
        elif content_type == "linkedin":
            return "write_linkedin"

    @listen(or_("write_blog", "rewrite_blog"))
    def handle_write_blog(self):

        blog_post = self.state.blog_post

        llm = LLM(model="gpt-4o-mini", response_format=BlogPost)

        if blog_post:
            result = llm.call(
                f"""
                You wrote this blog post on {self.state.topic}, but it does not have a good SEO score because {self.state.score.reason} 
                
                Improve it.

                <blog post>
                {self.state.blog_post.model_dump_json()}
                </blog post>

                Use the following research.

                <research>
                ================
                {self.state.research}
                ================
                </research>
                """
            )
        else:
            result = llm.call(
                f"""
                Make a blog post on the topic {self.state.topic} using the following research:

                <research>
                ================
                {self.state.research}
                ================
                </research>
                """
            )

        self.state.blog_post = result

    @listen(or_("write_tweet", "rewrite_tweet"))
    def handle_write_tweet(self):

        tweet = self.state.tweet

        llm = LLM(model="gpt-4o-mini", response_format=Tweet)

        if tweet:
            result = llm.call(
                f"""
                You wrote this tweet on {self.state.topic}, but it does not have a good virality score because {self.state.score.reason} 
                
                Improve it.
                
                <tweet>
                {self.state.tweet.model_dump_json()}
                </tweet>
                
                Use the following research.
                
                <research>
                ================
                {self.state.research}
                ================
                </research>
                """
            )
        else:
            result = llm.call(
                f"""
                Make a tweet on the topic {self.state.topic} using the following research:

                <research>
                ================
                {self.state.research}
                ================
                </research>
                """
            )

        self.state.tweet = result

    @listen(or_("write_linkedin", "rewrite_linkedin"))
    def handle_write_linkedin(self):

        linkedin_post = self.state.linkedin_post

        llm = LLM(model="gpt-4o-mini", response_format=LinkedInPost)

        if linkedin_post:
            result = llm.call(
                f"""
                You wrote this LinkedIn post on {self.state.topic}, but it does not have a good virality score because {self.state.score.reason} 
                
                Improve it.
                
                <linkedin post>
                {self.state.linkedin_post.model_dump_json()}
                </linkedin post>
                
                Use the following research.
                
                <research>
                ================
                {self.state.research}
                ================
                </research>
                """
            )
        else:
            result = llm.call(
                f"""
                Make a LinkedIn post on the topic {self.state.topic} using the following research:

                <research>
                ================
                {self.state.research}
                ================
                </research>
                """
            )

        self.state.linkedin_post = result

    @listen(handle_write_blog)
    def check_seo(self):
        result = (
            SeoCrew()
            .crew()
            .kickoff(
                inputs={
                    "blog_post": self.state.blog_post.model_dump_json(),
                    "topic": self.state.topic,
                }
            )
        )
        self.state.score = result.pydantic

    @listen(or_(handle_write_tweet, handle_write_linkedin))
    def check_virality(self):
        result = (
            ViralityCrew()
            .crew()
            .kickoff(
                inputs={
                    "content": (
                        self.state.tweet.model_dump_json()
                        if self.state.content_type == "tweet"
                        else self.state.linkedin_post.model_dump_json()
                    ),
                    "content_type": self.state.content_type,
                    "topic": self.state.topic,
                }
            )
        )
        self.state.score = result.pydantic

    @router(or_(check_seo, check_virality))
    def check_passed_router(self):
        content_type = self.state.content_type
        if self.state.score.score >= 7:
            return "check_passed"
        else:
            if content_type == "blog":
                return "rewrite_blog"
            elif content_type == "tweet":
                return "rewrite_tweet"
            elif content_type == "linkedin":
                return "rewrite_linkedin"

    @listen("check_passed")
    def finalize_content(self):
        """Finalize the content"""
        print("🎉 Finalizing content...")

        if self.state.content_type == "blog":
            print(f"📝 Blog Post: {self.state.blog_post.title}")
            print(f"🔍 SEO Score: {self.state.score.score}/100")
        elif self.state.content_type == "tweet":
            print(f"🐦 Tweet: {self.state.tweet}")
            print(f"🚀 Virality Score: {self.state.score.score}/100")
        elif self.state.content_type == "linkedin":
            print(f"💼 LinkedIn: {self.state.linkedin_post.title}")
            print(f"🚀 Virality Score: {self.state.score.score}/100")

        print("✅ Content ready for publication!")
        return (
            self.state.linkedin_post
            if self.state.content_type == "linkedin"
            else (
                self.state.tweet
                if self.state.content_type == "tweet"
                else self.state.blog_post
            )
        )


flow = ContentPipelineFlow()
result = flow.kickoff(
    inputs={"content_type": "blog", "topic": "A comprehensive guide to Brainrot"}
)
flow.plot()
