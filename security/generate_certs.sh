#!/bin/bash

# Generate certificate for a device using SentinelMesh CA

DEVICE_ID=$1

mkdir -p device_certs/$DEVICE_ID
cd device_certs/$DEVICE_ID

# Device private key
openssl genrsa -out device.key 2048

# Certificate Signing Request
openssl req -new -key device.key -out device.csr \
-subj "/CN=$DEVICE_ID"

# Sign with SentinelMesh CA
openssl x509 -req -in device.csr \
-CA ../../ca/ca.crt -CAkey ../../ca/ca.key \
-CAcreateserial -out device.crt \
-days 365 -sha256

echo "Certificates created for device: $DEVICE_ID"