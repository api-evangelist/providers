---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: quarter
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: documented
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 106
  human_in_the_loop: 8
  name: Runloop Agentic Access
  operation_count: 200
  slug: runloop-ai-agentic-access
  summary_line: 200 operations · 106 acting · 8 human-in-the-loop
api_count: 14
apis:
- baseURL: https://api.runloop.ai
  baseurl_source: declared
  description: The agents API from Runloop — 5 operation(s) for agents.
  name: Runloop Agents API
  phrasing_intents:
  - id: createAgent
    intent: Create an agent
    question: How do I create a new agent?
  - id: listAgents
    intent: List my agents
    question: Which agents do I have in my account?
  - id: getAgentDevboxCounts
    intent: Count devboxes per agent
    question: How many devboxes does each of my agents have?
  - id: listPublicAgents
    intent: List public agents
    question: What public agents are available to everyone?
  - id: getAgent
    intent: Get an agent
    question: How do I look up one agent by ID?
  - id: deleteAgent
    intent: Delete an agent
    question: How do I permanently delete an agent?
  phrasing_ops: 6
  slug: runloop-ai-agents-api
- baseURL: https://api.runloop.ai
  baseurl_source: declared
  description: The axons API from Runloop — 7 operation(s) for axons.
  name: Runloop Axons API
  phrasing_intents:
  - id: createAxon
    intent: Create an axon
    question: How do I create a new axon for a long-running workflow?
  - id: listActiveAxons
    intent: List active axons
    question: Which axons are currently active?
  - id: getAxon
    intent: Get an axon
    question: What is the state of a specific axon?
  - id: listAxonEvents
    intent: List events from an axon
    question: What events has an axon received?
  - id: publishToAxon
    intent: Publish an event to an axon
    question: How do I send a GitHub push event into an axon?
  - id: axonSqlBatch
    intent: Run several SQL statements in one transaction
    question: Can I run multiple SQL statements against an axon's database in a single transaction?
  - id: axonSqlQuery
    intent: Run a parameterized SQL query on an axon
    question: How do I query an axon's SQLite database with parameters?
  - id: subscribeToAxonSse
    intent: Stream an axon's event stream
    question: Can I stream an axon's events in real time?
  phrasing_ops: 8
  slug: runloop-ai-axons-api
- baseURL: https://api.runloop.ai
  baseurl_source: declared
  description: The Benchmark API from Runloop — 25 operation(s) for benchmark.
  name: Runloop Benchmark API
  phrasing_intents:
  - id: createBenchmarkJob
    intent: Create a benchmark job
    question: How do I create a benchmark job that runs scenarios on runloop?
  - id: listBenchmarkJobs
    intent: List benchmark jobs
    question: Which benchmark jobs have I created?
  - id: getBenchmarkJob
    intent: Get a benchmark job
    question: What is the status of a benchmark job I created?
  - id: listBenchmarkRuns
    intent: List benchmark runs
    question: Which benchmark runs have been run?
  - id: getBenchmarkRun
    intent: Get a benchmark run
    question: What happened in a particular benchmark run?
  - id: cancelBenchmarkRun
    intent: Cancel a benchmark run
    question: How do I stop a benchmark run that is still running?
  - id: completeBenchmarkRun
    intent: Mark a benchmark run as complete
    question: Can I mark a benchmark run as complete before it finishes?
  - id: downloadBenchmarkRunLogs
    intent: Download logs for a benchmark run
    question: Where do I get the logs from a benchmark run?
  phrasing_ops: 28
  slug: runloop-ai-benchmark-api
- baseURL: https://api.runloop.ai
  baseurl_source: declared
  description: The Blueprint API from Runloop — 11 operation(s) for blueprint.
  name: Runloop Blueprint API
  phrasing_intents:
  - id: createBlueprint
    intent: Build a custom container blueprint
    question: How do I build a custom container blueprint from a Dockerfile?
  - id: listImages
    intent: List my custom blueprints
    question: Which custom blueprints have I built?
  - id: createBlueprintFromInspection
    intent: Build a blueprint from a repository inspection
    question: Can I generate a blueprint automatically from a repository inspection?
  - id: listPublicBlueprints
    intent: List public blueprints
    question: What public blueprints are available to everyone?
  - id: getBlueprintMetadataKeys
    intent: List metadata keys for my blueprints
    question: Which metadata keys can I use to filter my blueprints?
  - id: getBlueprintMetadataValues
    intent: List values for a blueprint metadata key
    question: Which values exist for a given blueprint metadata key?
  - id: previewImage
    intent: Preview a blueprint's Dockerfile
    question: Can I see what the Dockerfile would look like before building a blueprint?
  - id: getPublicBlueprintMetadataKeys
    intent: List metadata keys for public blueprints
    question: Which metadata keys can I use to filter public blueprints?
  phrasing_ops: 12
  slug: runloop-ai-blueprint-api
- baseURL: https://api.runloop.ai
  baseurl_source: declared
  description: The Blueprint-Lifecycle API from Runloop — 3 operation(s) for blueprint-lifecycle.
  name: Runloop Blueprint-Lifecycle API
  phrasing_intents:
  - id: createBlueprint
    intent: Build a custom container Blueprint
    question: How do I build a custom container Blueprint from a Dockerfile?
  - id: createBlueprintFromInspection
    intent: Build a Blueprint from a repository inspection
    question: Can I generate a Blueprint directly from a repository inspection?
  - id: getBlueprint
    intent: Get a Blueprint's build status
    question: Has my Blueprint finished building?
  phrasing_ops: 3
  slug: runloop-ai-blueprint-lifecycle-api
- baseURL: https://api.runloop.ai
  baseurl_source: declared
  description: The Blueprint-ObservabilityTools API from Runloop — 2 operation(s) for blueprint-observabilitytools.
  name: Runloop Blueprint-ObservabilityTools API
  phrasing_intents:
  - id: previewImage
    intent: Preview a Blueprint's Dockerfile
    question: How do I see what the Dockerfile will look like before building a Blueprint?
  - id: blueprintLogs
    intent: Get a Blueprint's build logs
    question: Where can I see the build logs for a Blueprint?
  phrasing_ops: 2
  slug: runloop-ai-blueprint-observabilitytools-api
- baseURL: https://api.runloop.ai
  baseurl_source: declared
  description: The Devbox API from Runloop — 40 operation(s) for devbox.
  name: Runloop Devbox API
  phrasing_intents:
  - id: connectDevboxPtySession
    intent: Connect to a Devbox shell session
    question: How do I open an interactive bash shell on a Devbox?
  - id: controlDevboxPtySession
    intent: Resize or signal a Devbox shell session
    question: Can I resize the terminal window of a running Devbox session?
  - id: createDevbox
    intent: Create a Devbox
    question: How do I spin up a new Devbox with a custom setup script?
  - id: listDevboxes
    intent: List Devboxes
    question: Which Devboxes are running right now?
  - id: getDevboxDiskSnapshotList
    intent: List disk snapshots of a Devbox
    question: What disk snapshots exist for one of my Devboxes?
  - id: listPublicSnapshots
    intent: List public disk snapshots
    question: Which public disk snapshots are available to everyone?
  - id: getSnapshotMetadataKeys
    intent: List keys available for snapshot metadata
    question: What metadata keys can I use to filter disk snapshots?
  - id: getSnapshotMetadataValues
    intent: List values for a snapshot metadata key
    question: What values exist for a given snapshot metadata key?
  phrasing_ops: 42
  slug: runloop-ai-devbox-api
- baseURL: https://api.runloop.ai
  baseurl_source: declared
  description: The Devbox-FileTools API from Runloop — 4 operation(s) for devbox-filetools.
  name: Runloop Devbox-FileTools API
  phrasing_intents:
  - id: devboxDownloadFile
    intent: Download a file from a Devbox
    question: How do I download a binary file from my Devbox filesystem?
  - id: devboxReadFileContents
    intent: Read text from a Devbox file
    question: How do I read a text file from a Devbox as UTF-8?
  - id: devboxUploadFile
    intent: Upload a file to a Devbox
    question: How do I upload a large file to a Devbox?
  - id: devboxWriteFileContents
    intent: Write text to a Devbox file
    question: How do I write UTF-8 text to a file on a Devbox?
  phrasing_ops: 4
  slug: runloop-ai-devbox-filetools-api
- baseURL: https://api.runloop.ai
  baseurl_source: declared
  description: The Devbox-Lifecycle API from Runloop — 7 operation(s) for devbox-lifecycle.
  name: Runloop Devbox-Lifecycle API
  phrasing_intents:
  - id: createDevbox
    intent: Create a long-running Devbox for AI workflows
    question: How do I spin up a persistent Devbox to run long AI workflows?
  - id: updateDevbox
    intent: Rename or retag a Devbox
    question: Can I rename a Devbox I already created?
  - id: getDevbox
    intent: Get a Devbox's status and details
    question: Is my Devbox running yet?
  - id: keepAliveDevbox
    intent: Reset a Devbox's idle timer
    question: How do I keep a Devbox alive when it's idle?
  - id: resumeDevbox
    intent: Resume a suspended Devbox
    question: How do I bring back a Devbox I suspended earlier?
  - id: shutdownDevbox
    intent: Permanently stop a running Devbox
    question: How do I permanently shut down a Devbox?
  - id: suspendDevbox
    intent: Suspend a Devbox and snapshot its disk
    question: How do I pause a Devbox and save its disk state?
  - id: waitForDevboxStatus
    intent: Wait for a Devbox to reach a status
    question: How do I wait until a Devbox is running before sending it work?
  phrasing_ops: 8
  slug: runloop-ai-devbox-lifecycle-api
- baseURL: https://api.runloop.ai
  baseurl_source: declared
  description: The Devbox-NetworkTools API from Runloop — 4 operation(s) for devbox-networktools.
  name: Runloop Devbox-NetworkTools API
  phrasing_intents:
  - id: createDevboxPtyTunnel
    intent: Open a terminal tunnel to a running Devbox
    question: How do I get terminal access to a Devbox that is already running?
  - id: createDevboxSshKey
    intent: Generate an SSH key for a Devbox
    question: Can I get an SSH key to connect to my Devbox?
  - id: enableDevboxTunnel
    intent: Enable a V2 URL tunnel for a Devbox
    question: How do I get an encrypted URL to access a running Devbox?
  - id: removeDevboxTunnel
    intent: Remove a tunnel from a Devbox
    question: How do I remove the tunnel from a Devbox?
  phrasing_ops: 4
  slug: runloop-ai-devbox-networktools-api
- baseURL: https://api.runloop.ai
  baseurl_source: declared
  description: The Devbox-ObservabilityTools API from Runloop — 3 operation(s) for devbox-observabilitytools.
  name: Runloop Devbox-ObservabilityTools API
  phrasing_intents:
  - id: listDevboxLogs
    intent: Get a Devbox's logs
    question: How do I see the logs from a running or completed Devbox?
  - id: tailDevboxLogs
    intent: Live tail a Devbox's logs
    question: Can I stream a Devbox's logs in real time?
  - id: getDevboxResourceUsage
    intent: Get a Devbox's CPU, memory and disk usage
    question: How much CPU and memory has a Devbox used?
  phrasing_ops: 3
  slug: runloop-ai-devbox-observabilitytools-api
- baseURL: https://api.runloop.ai
  baseurl_source: declared
  description: The Devbox-PersistenceTools API from Runloop — 11 operation(s) for devbox-persistencetools.
  name: Runloop Devbox-PersistenceTools API
  phrasing_intents:
  - id: getDevboxDiskSnapshotList
    intent: List a Devbox's disk snapshots
    question: What snapshots exist of a particular Devbox?
  - id: listPublicSnapshots
    intent: List public disk snapshots
    question: Which disk snapshots are public and available to everyone?
  - id: getSnapshotMetadataKeys
    intent: List metadata keys for snapshots
    question: What metadata keys can I use to filter snapshots?
  - id: getSnapshotMetadataValues
    intent: List values for a snapshot metadata key
    question: What values exist for a given snapshot metadata key?
  - id: getPublicSnapshotMetadataKeys
    intent: List metadata keys for public snapshots
    question: Which metadata keys can I use to filter public snapshots?
  - id: getPublicSnapshotMetadataValues
    intent: List values of a public snapshot metadata key
    question: What values are set for a metadata key on public disk snapshots?
  - id: updateDiskSnapshot
    intent: Update a disk snapshot's metadata
    question: Can I rename or change the metadata of an existing snapshot?
  - id: deleteSnapshot
    intent: Delete a disk snapshot
    question: How do I delete a snapshot I no longer need?
  phrasing_ops: 11
  slug: runloop-ai-devbox-persistencetools-api
- baseURL: https://api.runloop.ai
  baseurl_source: declared
  description: The Devbox-ShellTools API from Runloop — 9 operation(s) for devbox-shelltools.
  name: Runloop Devbox-ShellTools API
  phrasing_intents:
  - id: connectDevboxPtySession
    intent: Open an interactive shell session on a Devbox
    question: How do I open an interactive bash shell on my Devbox?
  - id: controlDevboxPtySession
    intent: Resize or send signals to a Devbox PTY session
    question: How do I resize the terminal of a Devbox shell session?
  - id: queryAsyncCommand
    intent: Check the output of a running Devbox command
    question: What output has a long-running command on my Devbox produced so far?
  - id: killAsyncExecution
    intent: Kill a running Devbox command
    question: How do I stop a long-running command on my Devbox?
  - id: sendStdIn
    intent: Send input to a running Devbox command
    question: How do I feed input to a command that's waiting for stdin on my Devbox?
  - id: waitForCommandCompletion
    intent: Wait for a Devbox command to finish
    question: How do I wait until a Devbox command has finished running?
  - id: executeCommand
    intent: Run a command on a Devbox and wait for it
    question: How do I run a command on my Devbox and get its output back right away?
  - id: execAsyncCommand
    intent: Run a command on a Devbox asynchronously
    question: How do I run a command on my Devbox without waiting for it to finish?
  phrasing_ops: 9
  slug: runloop-ai-devbox-shelltools-api
- baseURL: https://api.runloop.ai
  baseurl_source: declared
  description: The executions API from Runloop — 2 operation(s) for executions.
  name: Runloop Executions API
  phrasing_intents:
  - id: streamStdErrUpdates
    intent: Stream a Devbox execution's stderr
    question: How do I see the error output of a Devbox execution in real time?
  - id: streamStdOutUpdates
    intent: Stream a Devbox execution's stdout
    question: How do I watch the output of a Devbox execution as it runs?
  phrasing_ops: 2
  slug: runloop-ai-executions-api
- baseURL: https://api.runloop.ai
  baseurl_source: declared
  description: The gateway-configs API from Runloop — 3 operation(s) for gateway-configs.
  name: Runloop Gateway Configs API
  phrasing_intents:
  - id: createGatewayConfig
    intent: Create a gateway config
    question: How do I proxy requests to a target endpoint through the agent gateway?
  - id: listGatewayConfigs
    intent: List gateway configs
    question: Which gateway configs exist for my account?
  - id: getGatewayConfig
    intent: Get a gateway config
    question: What endpoint and auth mechanism does a gateway config use?
  - id: updateGatewayConfig
    intent: Update a gateway config
    question: Can I change the endpoint or auth mechanism of an existing gateway config?
  - id: deleteGatewayConfig
    intent: Delete a gateway config
    question: How do I remove a gateway config I no longer use?
  phrasing_ops: 5
  slug: runloop-ai-gateway-configs-api
- baseURL: https://api.runloop.ai
  baseurl_source: declared
  description: The mcp-configs API from Runloop — 3 operation(s) for mcp-configs.
  name: Runloop MCP Configs API
  phrasing_intents:
  - id: createMcpConfig
    intent: Connect to an MCP server
    question: How do I connect my agent to an MCP server?
  - id: listMcpConfigs
    intent: List MCP configurations
    question: Which MCP configs are set up for my account?
  - id: getMcpConfig
    intent: Get an MCP config
    question: What endpoint and allowed tools does a given MCP config have?
  - id: updateMcpConfig
    intent: Update an MCP config
    question: Can I change the endpoint of an existing MCP config?
  - id: deleteMcpConfig
    intent: Delete an MCP config
    question: Can I remove an MCP config I no longer use?
  phrasing_ops: 5
  slug: runloop-ai-mcp-configs-api
- baseURL: https://api.runloop.ai
  baseurl_source: declared
  description: The network-policies API from Runloop — 3 operation(s) for network-policies.
  name: Runloop Network Policies API
  phrasing_intents:
  - id: createNetworkPolicy
    intent: Create a network egress policy
    question: How do I block all egress traffic from my devboxes by default?
  - id: listNetworkPolicies
    intent: List network egress policies
    question: Which network egress policies are defined for my account?
  - id: getNetworkPolicy
    intent: Get a network egress policy
    question: What hostnames and gateways does a given network policy allow?
  - id: updateNetworkPolicy
    intent: Update a network egress policy
    question: Can I change the allowed hostnames on an existing network policy?
  - id: deleteNetworkPolicy
    intent: Delete a network egress policy
    question: Can I delete a network policy I no longer use?
  phrasing_ops: 5
  slug: runloop-ai-network-policies-api
- baseURL: https://api.runloop.ai
  baseurl_source: declared
  description: The objects API from Runloop — 8 operation(s) for objects.
  name: Runloop Objects API
  phrasing_intents:
  - id: createObject
    intent: Create a storage object
    question: How do I upload content as a storage object?
  - id: listObjects
    intent: List my account's storage objects
    question: Which storage objects do I have in my account?
  - id: listPublicObjects
    intent: List public storage objects
    question: What public storage objects are available to everyone?
  - id: getObjectMetadataKeys
    intent: List metadata keys available for filtering
    question: Which metadata keys can I use to filter my objects?
  - id: getObjectMetadataValues
    intent: List values for a metadata key
    question: What values exist for a given metadata key?
  - id: getObject
    intent: Get a storage object
    question: How do I fetch the content of a storage object?
  - id: completeObject
    intent: Mark an upload as complete
    question: How do I finish uploading an object so it becomes read-only?
  - id: deleteObject
    intent: Delete a storage object
    question: How do I permanently delete a storage object?
  phrasing_ops: 9
  slug: runloop-ai-objects-api
- baseURL: https://api.runloop.ai
  baseurl_source: declared
  description: The restricted_keys API from Runloop — 1 operation(s) for restricted_keys.
  name: Runloop Restricted Keys API
  phrasing_intents:
  - id: createRestrictedKey
    intent: Create a restricted API key
    question: How do I create an API key that can only access certain resources?
  phrasing_ops: 1
  slug: runloop-ai-restricted-keys-api
- baseURL: https://api.runloop.ai
  baseurl_source: declared
  description: The Scenario API from Runloop — 17 operation(s) for scenario.
  name: Runloop Scenario API
  phrasing_intents:
  - id: createScenario
    intent: Create an AI coding evaluation scenario
    question: How do I define a new AI coding evaluation scenario?
  - id: listScenarios
    intent: List AI coding evaluation scenarios
    question: Which AI coding evaluation scenarios have I created?
  - id: listPublicScenarios
    intent: List public AI coding evaluation scenarios
    question: What public coding evaluation scenarios are available to everyone?
  - id: getScenarioMetadataKeys
    intent: List metadata keys for filtering scenarios
    question: What metadata keys can I use to filter my scenarios?
  - id: getScenarioMetadataValues
    intent: List values for a scenario metadata key
    question: Which scenario values exist for a given metadata key?
  - id: listScenarioRuns
    intent: List runs of AI coding evaluation scenarios
    question: Which scenario runs have I started?
  - id: getScenarioRun
    intent: Get a scenario run
    question: How do I see the details of one scenario run?
  - id: cancelScenarioRun
    intent: Cancel a running scenario run
    question: How do I stop a scenario run that is still running?
  phrasing_ops: 21
  slug: runloop-ai-scenario-api
- baseURL: https://api.runloop.ai
  baseurl_source: declared
  description: The ScenarioScorer API from Runloop — 2 operation(s) for scenarioscorer.
  name: Runloop ScenarioScorer API
  phrasing_intents:
  - id: createCustomScorer
    intent: Create a custom scenario scorer
    question: How do I score scenarios with my own bash script?
  - id: listScenarioScorers
    intent: List scenario scorers
    question: Which scenario scorers are available for scoring my agent's behavior?
  - id: updateCustomScorer
    intent: Update a custom scenario scorer
    question: How do I change the bash script of an existing scenario scorer?
  - id: retrieveScenarioScorers
    intent: Get a scenario scorer
    question: What type and script does a particular scenario scorer use?
  phrasing_ops: 4
  slug: runloop-ai-scenarioscorer-api
- baseURL: https://api.runloop.ai
  baseurl_source: declared
  description: The secrets API from Runloop — 3 operation(s) for secrets.
  name: Runloop Secrets API
  phrasing_intents:
  - id: createSecret
    intent: Create a secret
    question: How do I store a password as a secret so it can be used in Devboxes?
  - id: listSecrets
    intent: List secrets
    question: Which secrets are stored in my RunLoop account?
  - id: getSecret
    intent: Get a secret's details
    question: Can I look up a secret by name to check it exists?
  - id: updateSecret
    intent: Update a secret's value
    question: How do I rotate a secret's value?
  - id: deleteSecret
    intent: Delete a secret
    question: How do I permanently remove a secret?
  phrasing_ops: 5
  slug: runloop-ai-secrets-api
- baseURL: https://api.runloop.ai
  baseurl_source: declared
  description: The streaming API from Runloop — 2 operation(s) for streaming.
  name: Runloop Streaming API
  phrasing_intents:
  - id: streamStdErrUpdates
    intent: Stream a devbox execution's stderr
    question: How do I watch the error output of a long-running devbox execution?
  - id: streamStdOutUpdates
    intent: Stream a devbox execution's stdout
    question: How do I follow the output of a devbox execution in real time?
  phrasing_ops: 2
  slug: runloop-ai-streaming-api
- baseURL: https://api.runloop.ai
  baseurl_source: declared
  description: The API Keys API from Runloop — 1 operation(s) for api keys.
  name: Runloop API Keys API
  phrasing_intents:
  - id: createAPIKey
    intent: Create an API key
    question: How do I generate a new API key for my account?
  phrasing_ops: 1
  slug: runloop-ai-api-keys-api
arazzos:
- description: Create and complete a storage object, generate its download URL, then boot a devbox and pull the artifact into it.
  name: Runloop Bootstrap a Devbox from an Object Artifact
  slug: runloop-ai-bootstrap-devbox-from-object-workflow
- description: Build a custom blueprint image, poll until the build completes, then launch a devbox from it and wait for running.
  name: Runloop Build Blueprint and Launch Devbox
  slug: runloop-ai-build-blueprint-and-launch-devbox-workflow
- description: Define a repeatable AI coding evaluation scenario, start a run of it, poll until it is scored, then complete the run.
  name: Runloop Create Scenario and Run It
  slug: runloop-ai-create-scenario-and-run-workflow
- description: Synchronously snapshot a running devbox's disk to preserve its state, then permanently shut the devbox down.
  name: Runloop Graceful Snapshot and Shutdown
  slug: runloop-ai-graceful-snapshot-and-shutdown-workflow
- description: Create a devbox, wait for it to reach running, then execute a shell command asynchronously and wait for completion.
  name: Runloop Provision Devbox and Run a Command
  slug: runloop-ai-provision-and-run-command-workflow
- description: Create a storage object, mark its upload complete to make it read-only, then generate a presigned download URL for it.
  name: Runloop Publish an Object Artifact
  slug: runloop-ai-publish-object-artifact-workflow
- description: Start a run of an existing scenario, wait for it to be running, trigger scoring, then complete the run.
  name: Runloop Score a Running Scenario Run
  slug: runloop-ai-score-running-scenario-run-workflow
- description: Take an asynchronous disk snapshot of a running devbox, poll until it completes, then launch a new devbox from that snapshot.
  name: Runloop Snapshot and Restore a Devbox
  slug: runloop-ai-snapshot-and-restore-devbox-workflow
- description: Suspend a running devbox to free compute, wait until it is suspended, then resume it and wait until it is running again.
  name: Runloop Suspend and Resume a Devbox
  slug: runloop-ai-suspend-and-resume-devbox-workflow
- description: Boot a devbox, write a file into it, run a command that transforms the file, then read the resulting contents back.
  name: Runloop Write, Execute, and Read a File on a Devbox
  slug: runloop-ai-write-execute-read-file-workflow
artifact_total: 120
collections:
- collection_type: postman
  name: Runloop Agents API
  slug: postman-runloop-agents-api
- collection_type: postman
  name: Runloop API Keys API
  slug: postman-runloop-apikeys-api
- collection_type: postman
  name: Runloop Axons API
  slug: postman-runloop-axons-api
- collection_type: postman
  name: Runloop Benchmark API
  slug: postman-runloop-benchmark-api
- collection_type: postman
  name: Runloop Blueprint API
  slug: postman-runloop-blueprint-api
- collection_type: postman
  name: Runloop Devbox API
  slug: postman-runloop-devbox-api
- collection_type: postman
  name: Runloop Executions API
  slug: postman-runloop-executions-api
- collection_type: postman
  name: Runloop Gateway Configs API
  slug: postman-runloop-gateway-configs-api
- collection_type: postman
  name: Runloop MCP Configs API
  slug: postman-runloop-mcp-configs-api
- collection_type: postman
  name: Runloop Network Policies API
  slug: postman-runloop-network-policies-api
- collection_type: postman
  name: Runloop Objects API
  slug: postman-runloop-objects-api
- collection_type: postman
  name: Runloop Scenario API
  slug: postman-runloop-scenario-api
- collection_type: postman
  name: Runloop Secrets API
  slug: postman-runloop-secrets-api
- collection_type: open
  name: Runloop Agents API
  slug: open-runloop-agents-api
- collection_type: open
  name: Runloop agents API
  slug: open-runloop-ai-agents-api
- collection_type: open
  name: Runloop agents apikeys API
  slug: open-runloop-ai-apikeys-api
- collection_type: open
  name: Runloop agents axons API
  slug: open-runloop-ai-axons-api
- collection_type: open
  name: Runloop agents Benchmark API
  slug: open-runloop-ai-benchmark-api
- collection_type: open
  name: Runloop agents Blueprint API
  slug: open-runloop-ai-blueprint-api
- collection_type: open
  name: Runloop agents Blueprint-Lifecycle API
  slug: open-runloop-ai-blueprint-lifecycle-api
- collection_type: open
  name: Runloop agents Blueprint-ObservabilityTools API
  slug: open-runloop-ai-blueprint-observabilitytools-api
- collection_type: open
  name: Runloop agents Devbox API
  slug: open-runloop-ai-devbox-api
- collection_type: open
  name: Runloop agents Devbox-FileTools API
  slug: open-runloop-ai-devbox-filetools-api
- collection_type: open
  name: Runloop agents Devbox-Lifecycle API
  slug: open-runloop-ai-devbox-lifecycle-api
- collection_type: open
  name: Runloop agents Devbox-NetworkTools API
  slug: open-runloop-ai-devbox-networktools-api
- collection_type: open
  name: Runloop agents Devbox-ObservabilityTools API
  slug: open-runloop-ai-devbox-observabilitytools-api
- collection_type: open
  name: Runloop agents Devbox-PersistenceTools API
  slug: open-runloop-ai-devbox-persistencetools-api
- collection_type: open
  name: Runloop agents Devbox-ShellTools API
  slug: open-runloop-ai-devbox-shelltools-api
- collection_type: open
  name: Runloop agents executions API
  slug: open-runloop-ai-executions-api
- collection_type: open
  name: Runloop agents gateway-configs API
  slug: open-runloop-ai-gateway-configs-api
- collection_type: open
  name: Runloop agents mcp-configs API
  slug: open-runloop-ai-mcp-configs-api
- collection_type: open
  name: Runloop agents network-policies API
  slug: open-runloop-ai-network-policies-api
- collection_type: open
  name: Runloop agents objects API
  slug: open-runloop-ai-objects-api
- collection_type: open
  name: Runloop agents restricted_keys API
  slug: open-runloop-ai-restricted-keys-api
- collection_type: open
  name: Runloop agents Scenario API
  slug: open-runloop-ai-scenario-api
- collection_type: open
  name: Runloop agents ScenarioScorer API
  slug: open-runloop-ai-scenarioscorer-api
- collection_type: open
  name: Runloop agents secrets API
  slug: open-runloop-ai-secrets-api
- collection_type: open
  name: Runloop agents streaming API
  slug: open-runloop-ai-streaming-api
- collection_type: open
  name: RunLoop API
  slug: open-runloop-api
- collection_type: open
  name: Runloop API Keys API
  slug: open-runloop-apikeys-api
- collection_type: open
  name: Runloop Axons API
  slug: open-runloop-axons-api
- collection_type: open
  name: Runloop Benchmark API
  slug: open-runloop-benchmark-api
- collection_type: open
  name: Runloop Blueprint API
  slug: open-runloop-blueprint-api
- collection_type: open
  name: Runloop Devbox API
  slug: open-runloop-devbox-api
- collection_type: open
  name: Runloop Executions API
  slug: open-runloop-executions-api
- collection_type: open
  name: Runloop Gateway Configs API
  slug: open-runloop-gateway-configs-api
- collection_type: open
  name: Runloop MCP Configs API
  slug: open-runloop-mcp-configs-api
- collection_type: open
  name: Runloop Network Policies API
  slug: open-runloop-network-policies-api
- collection_type: open
  name: Runloop Objects API
  slug: open-runloop-objects-api
- collection_type: open
  name: Runloop Scenario API
  slug: open-runloop-scenario-api
- collection_type: open
  name: Runloop Secrets API
  slug: open-runloop-secrets-api
common:
- group: other
  href: https://artifacts.apis.io/runloop-ai/capabilities/runloop-ai-capability-edges.yml
  title: Runloop Business Capability Map
  type: CapabilityMap
  url: capabilities/runloop-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/runloop-ai/agentic-access/runloop-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/runloop-ai-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/runloop-ai/security/runloop-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/runloop-ai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/runloop-ai/security/runloop-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/runloop-ai-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/runloop-ai/authentication/runloop-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/runloop-ai-authentication.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/runloop/overview
- group: design
  href: https://artifacts.apis.io/runloop-ai/arazzo/runloop-ai-bootstrap-devbox-from-object-workflow.yml
  title: Runloop Bootstrap a Devbox from an Object Artifact
  type: Arazzo
  url: arazzo/runloop-ai-bootstrap-devbox-from-object-workflow.yml
- group: design
  href: https://artifacts.apis.io/runloop-ai/arazzo/runloop-ai-build-blueprint-and-launch-devbox-workflow.yml
  title: Runloop Build Blueprint and Launch Devbox
  type: Arazzo
  url: arazzo/runloop-ai-build-blueprint-and-launch-devbox-workflow.yml
- group: design
  href: https://artifacts.apis.io/runloop-ai/arazzo/runloop-ai-create-scenario-and-run-workflow.yml
  title: Runloop Create Scenario and Run It
  type: Arazzo
  url: arazzo/runloop-ai-create-scenario-and-run-workflow.yml
- group: design
  href: https://artifacts.apis.io/runloop-ai/arazzo/runloop-ai-graceful-snapshot-and-shutdown-workflow.yml
  title: Runloop Graceful Snapshot and Shutdown
  type: Arazzo
  url: arazzo/runloop-ai-graceful-snapshot-and-shutdown-workflow.yml
- group: design
  href: https://artifacts.apis.io/runloop-ai/arazzo/runloop-ai-provision-and-run-command-workflow.yml
  title: Runloop Provision Devbox and Run a Command
  type: Arazzo
  url: arazzo/runloop-ai-provision-and-run-command-workflow.yml
- group: design
  href: https://artifacts.apis.io/runloop-ai/arazzo/runloop-ai-publish-object-artifact-workflow.yml
  title: Runloop Publish an Object Artifact
  type: Arazzo
  url: arazzo/runloop-ai-publish-object-artifact-workflow.yml
- group: design
  href: https://artifacts.apis.io/runloop-ai/arazzo/runloop-ai-score-running-scenario-run-workflow.yml
  title: Runloop Score a Running Scenario Run
  type: Arazzo
  url: arazzo/runloop-ai-score-running-scenario-run-workflow.yml
- group: design
  href: https://artifacts.apis.io/runloop-ai/arazzo/runloop-ai-snapshot-and-restore-devbox-workflow.yml
  title: Runloop Snapshot and Restore a Devbox
  type: Arazzo
  url: arazzo/runloop-ai-snapshot-and-restore-devbox-workflow.yml
- group: design
  href: https://artifacts.apis.io/runloop-ai/arazzo/runloop-ai-suspend-and-resume-devbox-workflow.yml
  title: Runloop Suspend and Resume a Devbox
  type: Arazzo
  url: arazzo/runloop-ai-suspend-and-resume-devbox-workflow.yml
- group: design
  href: https://artifacts.apis.io/runloop-ai/arazzo/runloop-ai-write-execute-read-file-workflow.yml
  title: Runloop Write, Execute, and Read a File on a Devbox
  type: Arazzo
  url: arazzo/runloop-ai-write-execute-read-file-workflow.yml
- group: company
  title: ''
  type: Website
  url: https://runloop.ai
- group: docs
  title: ''
  type: Documentation
  url: https://docs.runloop.ai
- group: docs
  title: ''
  type: APIReference
  url: https://docs.runloop.ai/api-reference
- group: start
  title: ''
  type: Portal
  url: https://docs.runloop.ai
- group: start
  title: ''
  type: Signup
  url: https://platform.runloop.ai/signup
- group: commercial
  title: ''
  type: Pricing
  url: https://runloop.ai/pricing
- group: commercial
  href: https://artifacts.apis.io/runloop-ai/plans/runloop-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/runloop-ai-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/runloop-ai/rate-limits/runloop-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/runloop-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/runloop-ai/finops/runloop-ai-finops.yml
  title: ''
  type: FinOps
  url: finops/runloop-ai-finops.yml
- group: design
  href: https://artifacts.apis.io/runloop-ai/vocabulary/runloop-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/runloop-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/runloop-ai/rules/runloop-ai-rules.yml
  title: ''
  type: SpectralRules
  url: rules/runloop-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/runloop-ai/json-ld/runloop-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/runloop-context.jsonld
- group: operate
  title: ''
  type: StatusPage
  url: https://status.runloop.ai
- group: auth
  title: ''
  type: Security
  url: https://runloop.ai/security
- group: auth
  title: ''
  type: Compliance
  url: https://runloop.ai/security
- group: company
  title: ''
  type: Careers
  url: https://runloop.ai/careers
- group: company
  title: ''
  type: About
  url: https://runloop.ai/about
- group: company
  title: ''
  type: Blog
  url: https://runloop.ai/blog
- group: other
  title: ''
  type: Media
  url: https://runloop.ai/in-the-media
- group: operate
  title: ''
  type: ContactSales
  url: https://runloop.ai/contact
- group: build
  title: ''
  type: GitHub
  url: https://github.com/runloopai
- group: docs
  title: llms.txt
  type: Documentation
  url: https://docs.runloop.ai/llms.txt
- group: docs
  title: Quickstart
  type: Documentation
  url: https://docs.runloop.ai/docs/tutorials/quickstart
- group: docs
  title: Features
  type: Documentation
  url: https://docs.runloop.ai/docs/overview/runloop-features
- group: docs
  title: What is Runloop?
  type: Documentation
  url: https://docs.runloop.ai/docs/overview/what-is-runloop
- group: learn
  title: ''
  type: Tutorials
  url: https://docs.runloop.ai/docs/tutorials/overview
- group: build
  title: Python SDK
  type: SDKs
  url: https://github.com/runloopai/api-client-python
- group: build
  title: Python SDK Docs
  type: SDKs
  url: https://runloopai.github.io/api-client-python/
- group: build
  title: runloop-api-client
  type: PythonPackage
  url: https://pypi.org/project/runloop-api-client/
- group: build
  title: TypeScript SDK
  type: SDKs
  url: https://github.com/runloopai/api-client-ts
- group: build
  title: TypeScript SDK Docs
  type: SDKs
  url: https://runloopai.github.io/api-client-ts/
- group: build
  title: '@runloop/api-client'
  type: NPMPackage
  url: https://www.npmjs.com/package/@runloop/api-client
- group: build
  title: rl-cli
  type: CLI
  url: https://github.com/runloopai/rl-cli
- group: build
  title: rl-cli docs
  type: CLI
  url: https://docs.runloop.ai/docs/tools/rl-cli
- group: other
  title: ''
  type: Homebrew
  url: https://github.com/runloopai/homebrew-tap
- group: build
  title: Remote Agents SDK (Axon broker clients)
  type: SDKs
  url: https://github.com/runloopai/remote-agents-sdk
- group: build
  title: Runloop Examples (cookbook)
  type: Tools
  url: https://github.com/runloopai/runloop-examples
- group: build
  title: deploy-agent GitHub Action
  type: Tools
  url: https://github.com/runloopai/deploy-agent
- group: build
  title: code-execution-agent
  type: Tools
  url: https://github.com/runloopai/code-execution-agent
- group: build
  title: AI Agent App Template
  type: Tools
  url: https://github.com/runloopai/ai-agent-app-template
- group: build
  title: Cursor Rules (Python)
  type: Tools
  url: https://docs.runloop.ai/static/files/runloop-python-client.mdc
- group: build
  title: Cursor Rules (TypeScript)
  type: Tools
  url: https://docs.runloop.ai/static/files/runloop-typescript-client.mdc
- group: build
  title: ComputeSDK (open-source code execution toolkit)
  type: Tools
  url: https://github.com/runloopai/computesdk
- group: build
  title: deepagents
  type: Tools
  url: https://github.com/runloopai/deepagents
- group: build
  title: codex-tax-man (Codex + W&B Weave starter)
  type: Tools
  url: https://github.com/runloopai/codex-tax-man
- group: build
  title: OpenAI Agents SDK + Runloop tutorial
  type: Integrations
  url: https://docs.runloop.ai/docs/tutorials/openai-agentssdk-runloop
- group: build
  title: OpenCode on Runloop
  type: Integrations
  url: https://docs.runloop.ai/docs/tutorials/opencode-runloop
- group: build
  title: Axon + ACP with OpenCode
  type: Integrations
  url: https://docs.runloop.ai/docs/tutorials/axon-acp-broker
- group: build
  title: GitHub Actions for agent deployment
  type: Integrations
  url: https://docs.runloop.ai/docs/devboxes/agents/deploying-with-github-actions
- group: docs
  title: Runloop MCP Server / AI Tools
  type: Documentation
  url: https://docs.runloop.ai/docs/tools/ai-tools
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/runloopai
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/runloopai
- group: operate
  title: support@runloop.ai
  type: Contact
  url: mailto:support@runloop.ai
created: '2026-05-25'
description: Runloop is the AI Agent Accelerator — secure code sandboxes (Devboxes), evaluation infrastructure (Benchmarks, Scenarios), and production-grade orchestration for AI coding agents at enterprise scale. The platform provides a single REST API and matched Python/TypeScript SDKs covering Devbox lifecycle, Blueprint image building, Snapshot branching, Agent registry, Axon event streams with Broker bridges, Storage Objects, Secrets, Network Policies, Agent Gateways, MCP Configs, and a turnkey eval framework (SWE-Bench Verified, SWE-smith, custom benchmarks). Runloop runs on a custom bare-metal hypervisor with microVM-level isolation and is SOC 2 Type II, HIPAA, and GDPR compliant, with VPC deployment available for regulated workloads. Founded 2023 by Jonathan Wall (Google File System lead, Google Wallet co-founder, Index CTO acquired by Stripe).
examples:
- key_count: 2
  name: Runloop Axon Subscribe Example
  slug: runloop-axon-subscribe-example
- key_count: 2
  name: Runloop Benchmark Run Example
  slug: runloop-benchmark-run-example
- key_count: 2
  name: Runloop Devbox Create Example
  slug: runloop-devbox-create-example
- key_count: 2
  name: Runloop Devbox Exec Example
  slug: runloop-devbox-exec-example
- key_count: 2
  name: Runloop Snapshot Create Example
  slug: runloop-snapshot-create-example
finops:
- has_sources: true
  method: derived
  name: Runloop Finops
  primary_unit: gb-hr
  service_category: ''
  slug: runloop-ai-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/runloop-ai.png
json_schemas:
- name: Runloop Agent
  property_count: 6
  slug: runloop-agent
- name: Runloop Api Key
  property_count: 4
  slug: runloop-api-key
- name: Runloop Axon
  property_count: 3
  slug: runloop-axon
- name: Runloop Benchmark Run
  property_count: 11
  slug: runloop-benchmark-run
- name: Runloop Benchmark
  property_count: 10
  slug: runloop-benchmark
- name: Runloop Blueprint
  property_count: 13
  slug: runloop-blueprint
- name: Runloop Devbox
  property_count: 18
  slug: runloop-devbox
- name: Runloop Execution
  property_count: 5
  slug: runloop-execution
- name: Runloop Gateway Config
  property_count: 7
  slug: runloop-gateway-config
- name: Runloop Launch Parameters
  property_count: 13
  slug: runloop-launch-parameters
- name: Runloop Mcp Config
  property_count: 6
  slug: runloop-mcp-config
- name: Runloop Network Policy
  property_count: 6
  slug: runloop-network-policy
- name: Runloop Object
  property_count: 9
  slug: runloop-object
- name: Runloop Restricted Key
  property_count: 5
  slug: runloop-restricted-key
- name: Runloop Scenario
  property_count: 10
  slug: runloop-scenario
- name: Runloop Secret
  property_count: 4
  slug: runloop-secret
- name: Runloop Snapshot
  property_count: 8
  slug: runloop-snapshot
- name: Runloop Tunnel
  property_count: 6
  slug: runloop-tunnel
json_structures:
- name: Runloop Devbox Structure
  property_count: 8
  slug: runloop-devbox-structure
jsonld:
- class_count: 52
  name: Runloop Context
  property_count: 19
  slug: runloop-context
layout: provider
modified: '2026-05-25'
name: Runloop
nav: Providers
network: true
overview: 'Runloop publishes 14 API contracts, indexed on the [APIs.io](https://apis.io/) network as 24 APIs, including Agents API, Axons API, Benchmark API, and 21 more. Tagged areas include Artificial Intelligence, AI Agents, Coding Agents, Sandbox, and Devboxes.


  The Runloop catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Runloop''s developer surface includes authentication, documentation, API reference, developer portal, signup flow, pricing, engineering blog, and 62 more developer resources.'
plans:
- name: Runloop Plans Pricing
  plan_count: 11
  slug: runloop-ai-plans-pricing
- name: Runloop Price Estimates
  plan_count: 0
  slug: runloop-ai-price-estimates
random_paper: 30
rate_limits:
- limit_count: 0
  name: Runloop Rate Limits
  slug: runloop-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Runloop — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 5
  slug: runloop-ai-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 49
  extends:
  - spectral:oas
  name: Runloop API Rules
  rule_count: 8
  severity_counts:
    error: 1
    hint: 2
    info: 0
    warn: 5
  slug: runloop-ai-rules
score:
  band: developing
  composite: 54.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.41
      facet: regulatory
      mean: 15.1
      score: 17.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 54.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.29
  coverage:
    artifact_dirs: 28
    catalog_earned: 84.0
    catalog_earned_first_party: 12.0
    catalog_gap: 31.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 27.3
    contract_quality: 69.9
    developer_ergonomics: 66.3
    discoverability: 78.6
    operational_transparency: 9.5
  previous_composite: 54.3
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 24
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/runloop-ai/runloop-ai-2026-06-20T193255.png
security:
- kind: authentication
  name: Runloop Authentication
  slug: runloop-ai-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Runloop Domain Security
  slug: runloop-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Runloop Trust Center
  slug: runloop-ai-trust-center
  summary_line: SOC 2, HIPAA, FedRAMP, GDPR
slug: runloop-ai
tags:
- Artificial Intelligence
- AI Agents
- Coding Agents
- Sandbox
- Devboxes
- Code Execution
- Evaluation
- Benchmarks
- SWE-Bench
- MCP
- Snapshots
- MicroVM
- Enterprise
- SOC 2
website: https://runloop.ai
---
