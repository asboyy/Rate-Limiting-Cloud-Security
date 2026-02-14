# CLOUD RESOURCE & LIMIT POLICY
cloud_resources = {
    "data_laporan": {
        "roles": ["ADMIN", "USER"],
        "max_request": 2
    },
    "data_gaji": {
        "roles": ["ADMIN"],
        "max_request": 2
    }
}

# USER & ROLE
users = {
    "admin": "ADMIN",
    "fahmi": "USER",
    "andi": "USER"
}

# TRACKING JUMLAH AKSES USER
access_counter = {}

# SISTEM BERJALAN TERUS
print("=== CLOUD RATE LIMITING SYSTEM ===")

while True:
    print("\n--- MENU AKSES CLOUD ---")
    print("Ketik 'exit' untuk keluar")

    username = input("Masukkan username: ")
    if username.lower() == "exit":
        print("Sistem dihentikan.")
        break

    resource_request = input("Masukkan resource cloud: ")

    if username not in users:
        print("User tidak terdaftar ❌")
        continue

    role = users[username]

    if resource_request not in cloud_resources:
        print("Resource tidak ditemukan ❌")
        continue

    if role not in cloud_resources[resource_request]["roles"]:
        print("Akses ditolak ❌")
        print("Role tidak memiliki izin")
        continue

    key = f"{username}_{resource_request}"
    access_counter[key] = access_counter.get(key, 0) + 1

    if access_counter[key] > cloud_resources[resource_request]["max_request"]:
        print("Akses diblokir ❌")
        print("Batas maksimum akses telah tercapai")
    else:
        print("Akses diberikan ✅")
        print(f"User     : {username}")
        print(f"Role     : {role}")
        print(f"Resource : {resource_request}")
        print(f"Akses ke : {access_counter[key]}")
