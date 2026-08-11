from dataclasses import dataclass
import string
@dataclass
class JobPosting:
    id: str
    title: str
    company: str
    url: str
    summary: str
    description: str


class JobManager:
    totaljobs = 0
    def __init__(self):
        self.jobs = {}

    def addJobs(job: JobPosting, self):
        self.jobs[job.id + job.title + ""] = job
        totaljobs += 1

    def removeJobs(jobId, jobTitle, self):
        self.jobs.pop(jobId + jobTitle + "", None)
        totajobs -= 1

