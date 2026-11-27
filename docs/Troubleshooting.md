# Troubleshooting

- **VBoxManage E_ACCESSDENIED:** start VirtualBox Manager in the same interactive Windows account that owns the VM registry, then rerun inspection. Do not elevate as another user if it changes the VM registry context.
- **Security log access denied:** run export from an elevated PowerShell session or an account with Event Log Readers rights on the source host.
- **No events:** enable the needed audit subcategories before generating activity; inspect the Security channel and time range.
- **No source IP:** Windows can record `-`, a workstation name, or no address depending on event type and logon path.
- **No 4740/4771:** these events typically require domain authentication and relevant audit policy. Standalone local auth may only show 4624/4625.
- **EVTX unsupported:** install requirements.txt in the active environment; alternatively export CSV with the supplied script.
- **PowerShell script policy:** inspect scripts first; execute from the repository in a suitable PowerShell session. Do not bypass organizational policy.
- **Domain join says a domain controller cannot be contacted:** verify both VMs use the same isolated network and subnet, and set client DNS to the DC's IP (`192.168.10.10`). From the client run `nslookup hcllab.test 192.168.10.10`; it should return the DC address. If it times out or cannot find the domain, check that the DNS Server service is running and the `hcllab.test` forward lookup zone exists on SRV1. Also verify the client and server clocks are close.
