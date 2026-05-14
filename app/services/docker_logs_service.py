import docker

client = docker.from_env()

def get_error_logs(
    container_name="kestra_aiops_platform-api-1"
):

    try:
        container = client.containers.get(container_name)

        logs = container.logs(
            tail=50
        ).decode()

        error_logs = []

        for line in logs.splitlines():

            if (
                "ERROR" in line
                or "Exception" in line
                or "Traceback" in line
            ):
                error_logs.append(line)

        return "\\n".join(error_logs)

    except Exception as e:
        return f"Error fetching logs: {str(e)}"
    
def get_docker_logs(container_name="kestra_aiops_platform-api-1"):

    try:
        container = client.containers.get(container_name)

        logs = container.logs(
            tail=20
        ).decode()

        return logs

    except Exception as e:
        return f"Error fetching logs: {str(e)}"