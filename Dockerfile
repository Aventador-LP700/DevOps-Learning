FROM python:3.15.3-alpine@sha256:13776e2caf0d34b5e76aedb7cec8682d4912b694e2cfda15ec7391124c1d211b
ENV PYTHONDONTWRITEBYTECODE=1 PYTHONUNBUFFERED=1
WORKDIR /lab
# Apply security fixes from the signed Alpine stable repository. The lab uses
# only the Python standard library, so it needs no package installer at runtime.
RUN apk add --no-cache --upgrade 'busybox>=1.38.0-r12' 'sqlite-libs>=3.54.1-r2' \
    && python -m pip uninstall --yes pip \
    && rm -r /usr/local/lib/python*/ensurepip \
    && addgroup -g 10001 learner && adduser -D -u 10001 -G learner learner \
    && mkdir /reports && chown learner:learner /reports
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
