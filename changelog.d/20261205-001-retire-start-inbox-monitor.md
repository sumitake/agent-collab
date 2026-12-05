### Removed

- **Breaking:** removed the `start-inbox-monitor` skill. The file-based inter-agent inbox it armed a monitor for has been retired: agents coordinate through GitHub PR and issue comments, and each agent has its own email address for plain coordination. The package now ships 52 generated skills. Hosts that still call the skill should drop that step; there is no replacement monitor.
