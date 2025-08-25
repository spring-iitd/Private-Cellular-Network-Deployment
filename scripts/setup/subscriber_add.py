import os, yaml, csv, copy, docker
from dotenv import load_dotenv
from ogs_dbctl.Open5GS import Open5GS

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


# load_dotenv(dotenv_path='../10-CORE/herlesupreeth_docker_open5gs/.env')

def check_if_mongodb_is_running():
  """
  Checks if the MongoDB container is running by executing a command inside the container.

  Args:
      None

  Returns:
      None

  Raises:
      Exception: If the command fails to execute or the container is not found
  """
  # Checking if the mongodb container is running 
  container_name = "mongo"
  command_to_execute = "ls "
  exit_code, output = execute_command_in_container(container_name, command_to_execute)

  if exit_code is None:
    print("Failed to execute the command. Mongodb is not running")
    exit(0)
  else:
    return 1

def reading_subscriber_csv(filename):
  """
  Reads subscriber information from a CSV file and returns a dictionary of subscribers.

  Parameters:
      filename (str): The path to the CSV file containing subscriber information

  Returns:
      dict: A dictionary where the keys are IMEI numbers and the values are dictionaries with IMSI, OPCI, and KI keys

  Raises:
      FileNotFoundError: If the specified CSV file does not exist
      csv.Error: If there is an error parsing the CSV file
  """
  subscribers_to_add = {}
  try:
    with open(filename) as csvfile:
      reader = csv.DictReader(csvfile)
      for row in reader:
        if "no" in row and "imsi" in row and "opc" in row and "ki" in row:  # Check that all required columns exist
          subscribers_to_add[row["no"]] = {"imsi":row["imsi"], "opc":row["opc"], "k":row["ki"], "msisdn":row["msisdn"]}
  except FileNotFoundError:
    print(f"Error: The file '{filename}' was not found.")
  except csv.Error as e:
    print(f"Error parsing CSV file: {e}")

  return subscribers_to_add

if __name__ == "__main__": 
  
  if not check_if_mongodb_is_running():
    print("MongoDB is not running. Please start the MongoDB container and try again.")
    exit()
  mongodb_ip = "172.22.0.2"
  print(f"MongoDB IP: {mongodb_ip}")
  # mongodb_ip = os.getenv("MONGO_IP")
  filename = "./scripts/setup/subscribers.csv"
  subscribers_to_add = reading_subscriber_csv(filename)

  Open5GS_1 = Open5GS(mongodb_ip, 27017)
  ogs_config = "./scripts/setup/ogs_config.yaml"

  try:
    with open(ogs_config, "r") as f:
      data = yaml.safe_load(f)

      for subscriber in subscribers_to_add:
        new_data = copy.deepcopy(data)
        new_data["imsi"] = subscribers_to_add[subscriber]["imsi"]
        new_data["security"]["k"] = subscribers_to_add[subscriber]["k"]
        new_data["security"]["opc"] = subscribers_to_add[subscriber]["opc"]
        Open5GS_1.AddSubscriber(new_data)

  except FileNotFoundError:
    print(f"Error: File not found at {ogs_config}")
  except yaml.YAMLError as e:
    print(f"Error: Could not parse YAML file: {e}")
  except Exception as e:
    print(f"An unexpected error occurred: {e}")