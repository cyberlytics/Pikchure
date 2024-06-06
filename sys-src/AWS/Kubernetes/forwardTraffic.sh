#!/bin/bash
if ! ps -ef | grep -v grep | grep -w -q "kubectl port-forward --address 0.0.0.0 svc/route-to-host 8000:8000"; then
    kubectl port-forward --address 0.0.0.0 svc/route-to-host 8000:8000 &
fi