from prompts import MATCHER_SYSTEM_PROMPT
from base_model_classes.match_result import MatchResult
from base_model_classes.job_description import JobD
from base_model_classes.resume import Resume
from resume_parser import parse_resume
from job_parser import parse_job
from input import JOB_TEXT, RESUME_TEXT
from llm_client import ask_llm


def match_resume(job: JobD, resume: Resume) -> MatchResult:

    user_prompt = f"""
    Job Description: {job.model_dump_json(indent=2)}
    Resume: {resume.model_dump_json(indent=2)}
    """

    return ask_llm(MATCHER_SYSTEM_PROMPT, user_prompt, MatchResult)


def meets_minimum_experience(job: JobD, resume: Resume) -> bool:
    # No minimum in the job, or years unknown: let it pass, HR decides.
    if resume.total_experience_years is None or job.minimum_experience is None:
        return True
    return resume.total_experience_years >= job.minimum_experience

if __name__ == "__main__":
    job=parse_job(JOB_TEXT)
    resume=parse_resume(RESUME_TEXT)

    if(meets_minimum_experience(job,resume)):
        match_result_object = match_resume(job, resume)
        print(f" Matcher Result : {match_result_object.model_dump_json(indent=2)}")
    else:
        print("Candidate has less experience than the job requires")
