# step 1 reading the data
with open("logins.txt") as f:
    lines = f.readlines()

# step 2 Storing data
failed_logins = 0
successful_logins = 0
internal_ips = []
external_ips = []
internal_addresses = 0
external_addresses = 0

for line in lines:
    username, ip, result = line.strip().split()
    # print(username, ip, result)   used for testing purposes I may delete later

# step 3 Conditional logic
    if result == "FAILURE":
        failed_logins += 1
    else:
        successful_logins += 1


# step 4 Using loops to classify IPs

    if ip.startswith(("192.168.", "10.", "172.16.")):
        internal_ips.append(ip)
        internal_addresses += 1

    else:
        external_ips.append(ip)
        external_addresses += 1

    with open("internal_ips.txt", "w") as out:  # creating the internal_ips.txt file
        for ip in internal_ips:
            out.write(ip + "\n")

    with open("external_ips.txt", "w") as out:  # creating the external_ips.txt file
        for ip in external_ips:
            out.write(ip + "\n")

# step 5 Output of summary to terminal and to Summary.txt

with open("summary.txt", "w") as out:

    print(f"Loaded {len(lines)} login records.")
    out.write(f"Loaded {len(lines)} login records.")

    print(f"Failed logins: {failed_logins}")
    out.write(f"\nFailed logins: {failed_logins}")

    print(f"Successful logins: {successful_logins}")
    out.write(f"\nSuccessful logins:  {successful_logins}")

    print(f"Internal ips: ", internal_addresses)
    out.write(f"\nInternal ips: {internal_addresses}")

    print(f"External ips: ", external_addresses)
    out.write(f"\nExternal ips: {external_addresses}")
