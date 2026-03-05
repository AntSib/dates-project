# $1 - SQLite db name
# $2 - PostgreSQL user name
# $3 - PostgreSQL host
# $4 - PostgreSQL db name

apk add pgloader
pgloader sqlite:///$1 pgsql://$2@$3/$4