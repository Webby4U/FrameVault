#for database commands

import sqlite3

conn = sqlite3.connect("media.db")
conn.execute("""create table if not exists users(
    user_id integer primary key,
    user_name text NOT NULL unique,
    user_pass text NOT NULL,
    created_at int not NULL default (unixepoch())

);""")

conn.execute("""create table if not exists images(
    img_id integer primary key,
    owner_id integer not null references users(user_id),  
    file_name text NOT NULL,
    file_size int not null check(file_size>=0),
    sha256_hash TEXT NOT NULL CHECK(length(sha256_hash) = 64),
    upload_date integer NOT NULL DEFAULT (unixepoch()),
    captured_at int
    );""")

conn.execute("""create table if not exists img_Access(
    img_id integer not null references images(img_id),
    user_id integer not null references users(user_id),
    permission integer not null check(permission in (0,1)),
    granted_by integer not null references users(user_id),
    granted_at integer not null default (unixepoch()),
    primary key (user_id,img_id)
);""")

conn.execute("""create table if not exists storage_Devices(
    storage_id integer primary key,
    device_uuid text not null unique,
    device_type integer not null check(device_type in (0,1,2,3,4,5)),
    mount_path text not null,
    total_capacity integer not null check(total_capacity>=102400),
    available_capacity integer not null check(available_capacity<=total_capacity and available_capacity>=0),
    health_status integer not null default(0) check(health_status in (0,1,2,3)),
    status integer not null check(status in (0,1,2,3,4)),
    last_seen integer not null default(unixepoch())
);""")

conn.execute("""create table if not exists img_Locations(
    location_id integer primary key,
    img_id integer not null references images(img_id),
    storage_id integer not null references storage(storage_id),
    relative_file_path text not null,
    replica_type integer not null check(replica_type in (0,1)),
    status integer not null check( status in (0,1,2,3)),
    last_verified integer,
    unique(img_id,storage_id)

);""")

result = conn.execute("SELECT name from sqlite_master where type='table'")
print(result.fetchall())

conn.close()