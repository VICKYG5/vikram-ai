"""
Job Manager
"""

from app.kernel.jobs.job import Job


class JobManager:

    def __init__(self):
        self._jobs = {}

    def create(self, name):

        job = Job(name=name)

        self._jobs[job.id] = job

        return job

    def get(self, job_id):
        return self._jobs.get(job_id)

    def remove(self, job_id):
        self._jobs.pop(job_id, None)

    def complete(self, job_id, result):

        job = self.get(job_id)

        if job is None:
            return

        job.status = "completed"
        job.result = result

    def fail(self, job_id, error):

        job = self.get(job_id)

        if job is None:
            return

        job.status = "failed"
        job.result = error

    def all(self):
        return list(self._jobs.values())

    def statistics(self):
        return {
            "count": len(self._jobs),
            "completed": len(
                [j for j in self._jobs.values() if j.status == "completed"]
            ),
            "failed": len(
                [j for j in self._jobs.values() if j.status == "failed"]
            ),
        }


job_manager = JobManager()
