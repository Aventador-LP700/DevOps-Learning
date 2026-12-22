FROM python:3.15.3-slim-bookworm@sha256:d774b04182cb28e408cc2857045ca7de23fcd4e813e901ea7c7038c0f43c8017
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1
WORKDIR /lab
RUN useradd --uid 10001 --create-home learner && mkdir /reports && chown learner:learner /reports
COPY --chown=learner:learner lab/ lab/
COPY --chown=learner:learner labs/ labs/
COPY --chown=learner:learner app/ app/
COPY --chown=learner:learner policies/ policies/
COPY --chown=learner:learner fixtures/ fixtures/
COPY --chown=learner:learner pipelines/ pipelines/
RUN touch /lab/.pipelineproof-container
USER 10001:10001
ENTRYPOINT ["python", "-m", "lab.cli"]
CMD ["run", "--output", "/reports"]
