# Day 10 – Docker Security and Best Practices

## Objective
Learn Docker security practices including non-root execution, read-only filesystems, resource limits, Linux capabilities, and privileged mode restrictions.

## 1. Run Containers as Non-Root

Tested the default Python container:

```bash
docker run --rm python:3.12-slim id
```

Result: The container ran as root (UID 0).

Tested non-root execution:

```bash
docker run --rm --user 1000:1000 python:3.12-slim id
```

Result: The container ran with UID 1000 and GID 1000.

## 2. Inspect Container User

```bash
docker run -d --name security-test python:3.12-slim sleep 300
docker inspect security-test --format '{{.Config.User}}'
docker exec security-test id
```

Result: An empty configured user means the image does not specify a user. The Python container ran as root by default.

## 3. Read-Only Filesystem

Created a container with a read-only root filesystem:

```bash
docker run -d --name readonly-test --read-only python:3.12-slim sleep 300
docker inspect readonly-test --format '{{.HostConfig.ReadonlyRootfs}}'
```

Result: `true`.

Tested writing to the root filesystem:

```bash
docker exec readonly-test touch /testfile
```

Result: Write operation failed with `Read-only file system`.

## 4. Writable Temporary Storage with tmpfs

Recreated the container with a writable temporary directory:

```bash
docker run -d --name readonly-tmpfs --read-only --tmpfs /tmp:rw,noexec,nosuid,size=64m python:3.12-slim sleep 300
docker exec readonly-tmpfs sh -c "touch /tmp/testfile && echo 'File created successfully'"
```

Result: File creation succeeded inside `/tmp`.

## 5. Apply CPU and Memory Limits

Created a container with resource limits:

```bash
docker run -d --name resource-test --memory=128m --cpus=0.5 python:3.12-slim sleep 300
```

Verified memory:

```bash
docker inspect resource-test --format '{{.HostConfig.Memory}}'
```

Result: `134217728` bytes (128 MB).

Verified CPU:

```bash
docker inspect resource-test --format '{{.HostConfig.NanoCpus}}'
```

Result: `500000000` (0.5 CPU core).

Monitored resource usage:

```bash
docker stats --no-stream resource-test
```

Note: The displayed memory statistics were `0B / 0B` on this host, so the configured limits were verified using `docker inspect`.

## 6. Linux Capabilities

Tested dropping all Linux capabilities:

```bash
docker run --rm --cap-drop=ALL python:3.12-slim sh -c "id && echo 'Container running without Linux capabilities'"
```

Combined non-root execution with dropped capabilities:

```bash
docker run --rm --user 1000:1000 --cap-drop=ALL python:3.12-slim sh -c "id && echo 'Non-root container with all capabilities dropped'"
```

Result: The process ran as UID 1000 with all Linux capabilities dropped.

## 7. Inspect Security Configuration

Created a restricted container:

```bash
docker run -d --name secure-test --user 1000:1000 --cap-drop=ALL python:3.12-slim sleep 300
```

Inspected its settings:

```bash
docker inspect secure-test --format 'User={{.Config.User}} CapDrop={{.HostConfig.CapDrop}}'
docker inspect secure-test --format 'Privileged={{.HostConfig.Privileged}}'
docker inspect secure-test --format 'User={{.Config.User}} Privileged={{.HostConfig.Privileged}} Readonly={{.HostConfig.ReadonlyRootfs}} CapDrop={{.HostConfig.CapDrop}}'
```

Result:
- User: `1000:1000`
- Privileged: `false`
- Readonly: `false`
- CapDrop: `[ALL]`

## 8. Key Learnings

- Run application containers as non-root users.
- Use `--read-only` to protect the container root filesystem.
- Use tmpfs for temporary writable storage.
- Apply memory and CPU limits to containers.
- Drop unnecessary Linux capabilities.
- Avoid privileged mode unless absolutely necessary.
- Inspect container configuration to verify security settings.

## 9. Interview Assessment

Score: 5/5

Topics covered:
- Non-root execution
- Read-only filesystems
- tmpfs
- CPU and memory limits
- Linux capabilities
- Privileged mode

## Conclusion

Completed hands-on Docker security practice by configuring non-root execution, read-only filesystems, temporary storage, resource limits, and Linux capability restrictions.
