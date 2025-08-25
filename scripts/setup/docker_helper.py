import docker

def execute_command_in_container(container_name, command):
  """
  Executes a command inside a running Docker container.

  Args:
      container_name (str): The name or ID of the container.
      command (str or list): The command to execute.  Can be a string or a list of strings.

  Returns:
      tuple: A tuple containing the exit code and the output of the command.
              Returns None, None if an error occurs.
  """
  try:
    client = docker.from_env()
    container = client.containers.get(container_name)
    # Execute the command
    exec_result = container.exec_run(command, stream=False, demux=True)
    # Get the output and exit code
    exit_code = exec_result.exit_code
    output = exec_result.output[0].decode()
    return exit_code, output

  except docker.errors.NotFound:
    print(f"Error: Container '{container_name}' not found.")
    return None, None
  except docker.errors.APIError as e:
    print(f"Error: Docker API error: {e}")
    return None, None
  except Exception as e:
    print(f"An unexpected error occurred: {e}")
    return None, None
