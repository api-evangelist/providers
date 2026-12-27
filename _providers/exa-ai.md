---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: self
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: verified
    mcp_tool_quality: full
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 66.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 33
  human_in_the_loop: 0
  name: Exa Agentic Access
  operation_count: 66
  slug: exa-ai-agentic-access
  summary_line: 66 operations · 33 acting
api_count: 8
apis:
- baseURL: https://api.exa.ai
  baseurl_source: declared
  description: The Agent API from Exa — 4 operation(s) for agent.
  name: Exa Agent API
  phrasing_intents:
  - id: createAgentRun
    intent: Start an Agent run
    question: How do I ask an Agent to answer a question for me?
  - id: listAgentRuns
    intent: List my team's Agent runs
    question: Which Agent runs has my team started recently?
  - id: getAgentRun
    intent: Get an Agent run
    question: What did an Agent return for a specific run?
  - id: deleteAgentRun
    intent: Delete an Agent run
    question: Can I permanently delete an Agent run?
  - id: cancelAgentRun
    intent: Cancel an Agent run
    question: How do I stop an Agent run that's still queued or running?
  - id: listAgentRunEvents
    intent: List events of an Agent run
    question: What happened during an Agent run, step by step?
  phrasing_ops: 6
  slug: exa-ai-agent-api
- baseURL: https://api.exa.ai
  baseurl_source: declared
  description: The Answer API from Exa — 1 operation(s) for answer.
  name: Exa Answer API
  phrasing_intents:
  - id: answer
    intent: Answer a search question with citations
    question: Can I get a direct answer to a question with sources cited?
  phrasing_ops: 1
  slug: exa-ai-answer-api
- baseURL: https://api.exa.ai
  baseurl_source: declared
  description: The Contents API from Exa — 1 operation(s) for contents.
  name: Exa Contents API
  phrasing_intents:
  - id: getContents
    intent: Get the text of URLs
    question: How do I get the full text of a web page?
  phrasing_ops: 1
  slug: exa-ai-contents-api
- baseURL: https://api.exa.ai
  baseurl_source: declared
  description: The Enrichments API from Exa — 3 operation(s) for enrichments.
  name: Exa Enrichments API
  phrasing_intents:
  - id: websets-enrichments-create
    intent: Create an enrichment for a webset
    question: How do I ask the agent to enrich every item in a webset?
  - id: websets-enrichments-update
    intent: Update a webset enrichment
    question: Can I change the description of an existing webset enrichment?
  - id: websets-enrichments-get
    intent: Get an enrichment
    question: What is the status of a webset enrichment?
  - id: websets-enrichments-delete
    intent: Delete a webset enrichment
    question: How do I delete an enrichment so its results are no longer available?
  - id: websets-enrichments-cancel
    intent: Cancel a running webset enrichment
    question: Can I stop an enrichment that is still running?
  phrasing_ops: 5
  slug: exa-ai-enrichments-api
- baseURL: https://api.exa.ai
  baseurl_source: declared
  description: The Events API from Exa — 2 operation(s) for events.
  name: Exa Events API
  phrasing_intents:
  - id: events-list
    intent: List system events
    question: What events have happened in my Exa account?
  - id: events-get
    intent: Get a single event
    question: What happened in a specific event?
  phrasing_ops: 2
  slug: exa-ai-events-api
- baseURL: https://api.exa.ai
  baseurl_source: declared
  description: The Imports API from Exa — 2 operation(s) for imports.
  name: Exa Imports API
  phrasing_intents:
  - id: imports-create
    intent: Create a data import
    question: How do I upload my data into a Webset?
  - id: imports-list
    intent: List data imports
    question: Which data imports have I created for my Webset?
  - id: imports-get
    intent: Get a data import
    question: What is the status of one import?
  - id: imports-update
    intent: Update an import's title or metadata
    question: Can I rename an import?
  - id: imports-delete
    intent: Delete a data import
    question: How do I delete an import?
  phrasing_ops: 5
  slug: exa-ai-imports-api
- baseURL: https://api.exa.ai
  baseurl_source: declared
  description: The Items API from Exa — 2 operation(s) for items.
  name: Exa Items API
  phrasing_intents:
  - id: websets-items-get
    intent: Get an item in a webset
    question: How do I fetch one item from a webset by its id?
  - id: websets-items-delete
    intent: Delete an item from a webset
    question: How do I remove an item from a webset?
  - id: websets-items-list
    intent: List items in a webset
    question: What items are in a webset?
  phrasing_ops: 3
  slug: exa-ai-items-api
- baseURL: https://api.exa.ai
  baseurl_source: declared
  description: The Monitors API from Exa — 6 operation(s) for monitors.
  name: Exa Monitors API
  phrasing_intents:
  - id: createMonitor
    intent: Create a recurring monitor
    question: How do I set up a monitor that runs my search on a schedule?
  - id: listMonitors
    intent: List monitors on the current team
    question: Which monitors are set up on my team?
  - id: batchMonitors
    intent: Pause, unpause or delete monitors in bulk
    question: How do I pause every monitor that matches a filter?
  - id: getMonitor
    intent: Get a monitor
    question: What search and schedule does a particular monitor have?
  - id: updateMonitor
    intent: Update a monitor
    question: How do I change the search a monitor runs?
  - id: deleteMonitor
    intent: Delete a monitor
    question: How do I permanently delete a monitor?
  - id: triggerMonitor
    intent: Run a monitor now
    question: How do I trigger a monitor immediately instead of waiting for its schedule?
  - id: monitors-create
    intent: Create a monitor for a Webset
    question: How do I keep a Webset updated with fresh data on a schedule?
  phrasing_ops: 12
  slug: exa-ai-monitors-api
- baseURL: https://api.exa.ai
  baseurl_source: declared
  description: The Monitors Runs API from Exa — 2 operation(s) for monitors runs.
  name: Exa Monitors Runs API
  phrasing_intents:
  - id: monitors-runs-list
    intent: List runs of a monitor
    question: What runs has a monitor run over time?
  - id: monitors-runs-get
    intent: Get one monitor run
    question: How do I see the details of a single run of a monitor?
  phrasing_ops: 2
  slug: exa-ai-monitors-runs-api
- baseURL: https://api.exa.ai
  baseurl_source: declared
  description: The Research API from Exa — 2 operation(s) for research.
  name: Exa Research API
  phrasing_intents:
  - id: ResearchController_listResearch
    intent: List research requests
    question: Which research requests have I submitted?
  - id: ResearchController_createResearch
    intent: Submit a research request
    question: How do I ask Exa to research a topic for me?
  - id: ResearchController_getResearch
    intent: Get a research request
    question: How do I check the status of a research request?
  phrasing_ops: 3
  slug: exa-ai-research-api
- baseURL: https://api.exa.ai
  baseurl_source: declared
  description: The Runs API from Exa — 2 operation(s) for runs.
  name: Exa Runs API
  phrasing_intents:
  - id: listRuns
    intent: List a monitor's runs
    question: What runs has a monitor run so far?
  - id: getRun
    intent: Get a monitor run
    question: What did a specific monitor run output?
  phrasing_ops: 2
  slug: exa-ai-runs-api
- baseURL: https://api.exa.ai
  baseurl_source: declared
  description: The Search API from Exa — 1 operation(s) for search.
  name: Exa Search API
  phrasing_intents:
  - id: search
    intent: Search the web with a prompt-engineered query
    question: How do I search the web with a prompt-engineered query?
  phrasing_ops: 1
  slug: exa-ai-search-api
- baseURL: https://api.exa.ai
  baseurl_source: declared
  description: The Searches API from Exa — 3 operation(s) for searches.
  name: Exa Searches API
  phrasing_intents:
  - id: websets-searches-create
    intent: Create a search on a webset
    question: How do I start a new search on a webset?
  - id: websets-searches-get
    intent: Get a search on a webset
    question: What are the results of a search I ran on a webset?
  - id: websets-searches-cancel
    intent: Cancel a running search
    question: How do I stop a search that is still running?
  phrasing_ops: 3
  slug: exa-ai-searches-api
- baseURL: https://admin-api.exa.ai/team-management
  baseurl_source: contract
  description: The Team Management API from Exa — 3 operation(s) for team management.
  name: Exa Team Management API
  phrasing_intents:
  - id: create-api-key
    intent: Create an API key for my team
    question: How do I create a new API key for my team?
  - id: list-api-keys
    intent: List my team's API keys
    question: Which API keys does my team have?
  - id: get-api-key
    intent: Get an API key
    question: What rate limit and budget does a specific API key have?
  - id: update-api-key
    intent: Update an API key
    question: Can I rename an existing API key?
  - id: delete-api-key
    intent: Delete an API key
    question: How do I revoke an API key my team no longer uses?
  - id: get-api-key-usage
    intent: Get API key usage and billing
    question: How much has a particular API key cost me this month?
  phrasing_ops: 6
  slug: exa-ai-team-management-api
- baseURL: https://api.exa.ai
  baseurl_source: declared
  description: The Teams API from Exa — 1 operation(s) for teams.
  name: Exa Teams API
  phrasing_intents:
  - id: teams-me-get
    intent: Get my team's concurrency usage
    question: How many concurrent requests is my team currently using?
  phrasing_ops: 1
  slug: exa-ai-teams-api
- baseURL: https://api.exa.ai
  baseurl_source: declared
  description: The Webhooks API from Exa — 2 operation(s) for webhooks.
  name: Exa Webhooks API
  phrasing_intents:
  - id: webhooks-create
    intent: Create a webhook
    question: How do I get notified when certain events happen?
  - id: webhooks-list
    intent: List webhooks
    question: Which webhooks are set up for my account?
  - id: webhooks-get
    intent: Get a webhook
    question: What URL and events does a particular webhook use?
  - id: webhooks-update
    intent: Update a webhook
    question: Can I change the URL a webhook posts to?
  - id: webhooks-delete
    intent: Delete a webhook
    question: How do I stop a webhook from firing?
  phrasing_ops: 5
  slug: exa-ai-webhooks-api
- baseURL: https://api.exa.ai
  baseurl_source: declared
  description: The Webhooks Attempts API from Exa — 1 operation(s) for webhooks attempts.
  name: Exa Webhooks Attempts API
  phrasing_intents:
  - id: webhooks-attempts-list
    intent: List a webhook's delivery attempts
    question: Did my webhook actually deliver to my endpoint?
  phrasing_ops: 1
  slug: exa-ai-webhooks-attempts-api
- baseURL: https://api.exa.ai
  baseurl_source: declared
  description: The Websets API from Exa — 3 operation(s) for websets.
  name: Exa Websets API
  phrasing_intents:
  - id: websets-create
    intent: Create a Webset
    question: How do I create a Webset that starts searching and importing right away?
  - id: websets-list
    intent: List Websets
    question: Which Websets have I created?
  - id: websets-get
    intent: Get a Webset
    question: What is the status of a particular Webset?
  - id: websets-update
    intent: Update a Webset's title or metadata
    question: Can I rename an existing Webset?
  - id: websets-delete
    intent: Delete a Webset
    question: How do I permanently delete a Webset?
  - id: websets-cancel
    intent: Cancel a running Webset
    question: Can I stop a Webset that is still running?
  phrasing_ops: 6
  slug: exa-ai-websets-api
- baseURL: https://api.exa.ai
  baseurl_source: declared
  description: The Websets Preview API from Exa — 1 operation(s) for websets preview.
  name: Exa Websets Preview API
  phrasing_intents:
  - id: websets-preview
    intent: Preview how a search will be turned into a webset
    question: How will a search query be decomposed into a webset before I create it?
  phrasing_ops: 1
  slug: exa-ai-websets-preview-api
- baseURL: https://api.exa.ai
  baseurl_source: declared
  description: The Batches API from Exa, for batches.
  name: Exa Batches API
  slug: exa-ai-batches-api
- baseURL: https://api.exa.ai
  baseurl_source: declared
  description: The FindSimilar API from Exa, for findsimilar.
  name: Exa Find Similar API
  slug: exa-ai-findsimilar-api
arazzos:
- description: Get a cited answer to a question, then deep-fetch the top citation.
  name: Exa Answer with Deep Sources
  slug: exa-ai-answer-with-deep-sources-workflow
- description: Kick off an Exa research task and poll until it completes, then read output.
  name: Exa Create and Poll Research
  slug: exa-ai-create-and-poll-research-workflow
- description: Create a Webset from a search, poll until it settles, then list its items.
  name: Exa Create Webset and List Items
  slug: exa-ai-create-webset-and-list-items-workflow
- description: Build a Webset, then add an enrichment column and poll until it completes.
  name: Exa Enrich Webset and Poll
  slug: exa-ai-enrich-webset-and-poll-workflow
- description: Build a Webset, add a follow-up search, and poll it to completion.
  name: Exa Expand Webset Search
  slug: exa-ai-expand-webset-search-workflow
- description: Find pages similar to a seed result, then fetch their full contents.
  name: Exa Find Similar and Fetch Contents
  slug: exa-ai-find-similar-and-fetch-contents-workflow
- description: Preview how a query decomposes, then commit it to a real Webset.
  name: Exa Preview then Create Webset
  slug: exa-ai-preview-then-create-webset-workflow
- description: Find the most recent research task and poll it until it completes.
  name: Exa Resume Latest Research
  slug: exa-ai-resume-latest-research-workflow
- description: Scout sources with a quick search, then launch and poll a deep research task.
  name: Exa Scout then Research
  slug: exa-ai-scout-then-research-workflow
- description: Run an Exa neural search and pull full page contents for the top result.
  name: Exa Search and Fetch Contents
  slug: exa-ai-search-and-fetch-contents-workflow
- description: Build a Webset, list its items, and deep-fetch the top item's contents.
  name: Exa Webset Item Deep Contents
  slug: exa-ai-webset-item-deep-contents-workflow
artifact_total: 110
asyncapis:
- description: ''
  name: Exa Ai Webhooks
  slug: exa-ai-webhooks
collections:
- collection_type: postman
  name: Exa Agent API
  slug: postman-exa-agent-api
- collection_type: postman
  name: Exa Monitors API
  slug: postman-exa-monitors-api
- collection_type: postman
  name: Exa Research API
  slug: postman-exa-research-api
- collection_type: postman
  name: Exa Search API
  slug: postman-exa-search-api
- collection_type: postman
  name: Exa Team API
  slug: postman-exa-team-api
- collection_type: postman
  name: Team Management API
  slug: postman-exa-team-management-api
- collection_type: postman
  name: Exa Websets API
  slug: postman-exa-websets-api
- collection_type: open
  name: Exa Agent API
  slug: open-exa-agent-api
- collection_type: open
  name: Exa Agent API
  slug: open-exa-ai-agent-api
- collection_type: open
  name: Exa Agent Answer API
  slug: open-exa-ai-answer-api
- collection_type: open
  name: Exa Agent Contents API
  slug: open-exa-ai-contents-api
- collection_type: open
  name: Exa Agent Enrichments API
  slug: open-exa-ai-enrichments-api
- collection_type: open
  name: Exa Agent Events API
  slug: open-exa-ai-events-api
- collection_type: open
  name: Exa Agent Imports API
  slug: open-exa-ai-imports-api
- collection_type: open
  name: Exa Agent Items API
  slug: open-exa-ai-items-api
- collection_type: open
  name: Exa Agent Monitors API
  slug: open-exa-ai-monitors-api
- collection_type: open
  name: Exa Agent Monitors Runs API
  slug: open-exa-ai-monitors-runs-api
- collection_type: open
  name: Exa Agent Research API
  slug: open-exa-ai-research-api
- collection_type: open
  name: Exa Agent Runs API
  slug: open-exa-ai-runs-api
- collection_type: open
  name: Exa Agent Search API
  slug: open-exa-ai-search-api
- collection_type: open
  name: Exa Agent Searches API
  slug: open-exa-ai-searches-api
- collection_type: open
  name: Exa Agent Team Management API
  slug: open-exa-ai-team-management-api
- collection_type: open
  name: Exa Agent Teams API
  slug: open-exa-ai-teams-api
- collection_type: open
  name: Exa Agent Webhooks API
  slug: open-exa-ai-webhooks-api
- collection_type: open
  name: Exa Agent Webhooks Attempts API
  slug: open-exa-ai-webhooks-attempts-api
- collection_type: open
  name: Exa Agent Websets API
  slug: open-exa-ai-websets-api
- collection_type: open
  name: Exa Monitors API
  slug: open-exa-monitors-api
- collection_type: open
  name: Exa Research API
  slug: open-exa-research-api
- collection_type: open
  name: Exa Search API
  slug: open-exa-search-api
- collection_type: open
  name: Exa Team API
  slug: open-exa-team-api
- collection_type: open
  name: Team Management API
  slug: open-exa-team-management-api
- collection_type: open
  name: Exa Websets API
  slug: open-exa-websets-api
common:
- group: design
  href: https://artifacts.apis.io/exa-ai/rules/exa-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/exa-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/exa-ai/rules/exa-ai-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/exa-ai-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/exa-ai/vocabulary/exa-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/exa-ai-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/exa-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/exa-ai/asyncapi/exa-ai-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/exa-ai-webhooks.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.exa.ai/
- group: operate
  href: https://artifacts.apis.io/exa-ai/lifecycle/exa-ai-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/exa-ai-lifecycle.yml
- group: other
  href: https://artifacts.apis.io/exa-ai/hosts/exa-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/exa-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/exa-ai/integrations/exa-ai-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/exa-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/exa-ai/vendors/exa-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/exa-ai-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://exa.ai/security
- group: other
  href: https://artifacts.apis.io/exa-ai/capabilities/exa-ai-capability-edges.yml
  title: Exa Business Capability Map
  type: CapabilityMap
  url: capabilities/exa-ai-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.exa.ai/
- group: agent
  href: https://artifacts.apis.io/exa-ai/agentic-access/exa-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/exa-ai-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/exa-ai/security/exa-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/exa-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/exa-ai/security/exa-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/exa-ai-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/exa-ai/authentication/exa-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/exa-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/exa-ai/security/exa-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/exa-ai-trust-center.yml
- group: build
  href: https://artifacts.apis.io/exa-ai/packages/exa-ai-packages.yml
  title: ''
  type: Packages
  url: packages/exa-ai-packages.yml
- group: agent
  href: https://artifacts.apis.io/exa-ai/mcp/exa-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/exa-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/exa-ai/well-known/exa-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/exa-ai-well-known.yml
- group: agent
  href: https://artifacts.apis.io/exa-ai/llms/exa-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/exa-ai-llms.txt
- group: design
  href: https://artifacts.apis.io/exa-ai/conformance/exa-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/exa-ai-conformance.yml
- group: design
  href: https://artifacts.apis.io/exa-ai/errors/exa-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/exa-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/exa-ai/lifecycle/exa-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/exa-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/exa-ai/conventions/exa-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/exa-ai-conventions.yml
- group: operate
  href: https://artifacts.apis.io/exa-ai/changelog/exa-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/exa-ai-changelog.yml
- group: design
  href: https://artifacts.apis.io/exa-ai/data-model/exa-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/exa-ai-data-model.yml
- group: other
  href: https://artifacts.apis.io/exa-ai/overlays/exa-ai-search-api-overlay.yaml
  title: Exa Search API enhancements
  type: Overlay
  url: overlays/exa-ai-search-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/exa-ai/overlays/exa-ai-research-api-overlay.yaml
  title: Exa Research API enhancements
  type: Overlay
  url: overlays/exa-ai-research-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/exa-ai/overlays/exa-ai-monitors-api-overlay.yaml
  title: Exa Monitors API enhancements
  type: Overlay
  url: overlays/exa-ai-monitors-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/exa-ai/overlays/exa-ai-agent-api-overlay.yaml
  title: Exa Agent API enhancements
  type: Overlay
  url: overlays/exa-ai-agent-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/exa-ai/overlays/exa-ai-websets-api-overlay.yaml
  title: Exa Websets API enhancements
  type: Overlay
  url: overlays/exa-ai-websets-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/exa-ai/overlays/exa-ai-team-api-overlay.yaml
  title: Exa Team API enhancements
  type: Overlay
  url: overlays/exa-ai-team-api-overlay.yaml
- group: other
  href: https://artifacts.apis.io/exa-ai/overlays/exa-ai-team-management-api-overlay.yaml
  title: Exa Team Management API enhancements
  type: Overlay
  url: overlays/exa-ai-team-management-api-overlay.yaml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/exa/overview
- group: design
  href: https://artifacts.apis.io/exa-ai/arazzo/exa-ai-answer-with-deep-sources-workflow.yml
  title: Exa Answer with Deep Sources
  type: Arazzo
  url: arazzo/exa-ai-answer-with-deep-sources-workflow.yml
- group: design
  href: https://artifacts.apis.io/exa-ai/arazzo/exa-ai-create-and-poll-research-workflow.yml
  title: Exa Create and Poll Research
  type: Arazzo
  url: arazzo/exa-ai-create-and-poll-research-workflow.yml
- group: design
  href: https://artifacts.apis.io/exa-ai/arazzo/exa-ai-create-webset-and-list-items-workflow.yml
  title: Exa Create Webset and List Items
  type: Arazzo
  url: arazzo/exa-ai-create-webset-and-list-items-workflow.yml
- group: design
  href: https://artifacts.apis.io/exa-ai/arazzo/exa-ai-enrich-webset-and-poll-workflow.yml
  title: Exa Enrich Webset and Poll
  type: Arazzo
  url: arazzo/exa-ai-enrich-webset-and-poll-workflow.yml
- group: design
  href: https://artifacts.apis.io/exa-ai/arazzo/exa-ai-expand-webset-search-workflow.yml
  title: Exa Expand Webset Search
  type: Arazzo
  url: arazzo/exa-ai-expand-webset-search-workflow.yml
- group: design
  href: https://artifacts.apis.io/exa-ai/arazzo/exa-ai-find-similar-and-fetch-contents-workflow.yml
  title: Exa Find Similar and Fetch Contents
  type: Arazzo
  url: arazzo/exa-ai-find-similar-and-fetch-contents-workflow.yml
- group: design
  href: https://artifacts.apis.io/exa-ai/arazzo/exa-ai-preview-then-create-webset-workflow.yml
  title: Exa Preview then Create Webset
  type: Arazzo
  url: arazzo/exa-ai-preview-then-create-webset-workflow.yml
- group: design
  href: https://artifacts.apis.io/exa-ai/arazzo/exa-ai-resume-latest-research-workflow.yml
  title: Exa Resume Latest Research
  type: Arazzo
  url: arazzo/exa-ai-resume-latest-research-workflow.yml
- group: design
  href: https://artifacts.apis.io/exa-ai/arazzo/exa-ai-scout-then-research-workflow.yml
  title: Exa Scout then Research
  type: Arazzo
  url: arazzo/exa-ai-scout-then-research-workflow.yml
- group: design
  href: https://artifacts.apis.io/exa-ai/arazzo/exa-ai-search-and-fetch-contents-workflow.yml
  title: Exa Search and Fetch Contents
  type: Arazzo
  url: arazzo/exa-ai-search-and-fetch-contents-workflow.yml
- group: design
  href: https://artifacts.apis.io/exa-ai/arazzo/exa-ai-webset-item-deep-contents-workflow.yml
  title: Exa Webset Item Deep Contents
  type: Arazzo
  url: arazzo/exa-ai-webset-item-deep-contents-workflow.yml
- group: start
  title: ''
  type: Portal
  url: https://exa.ai
- group: docs
  title: ''
  type: Documentation
  url: https://exa.ai/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://exa.ai/docs/getting-started
- group: docs
  title: ''
  type: Documentation
  url: https://exa.ai/docs/reference/search-api-guide
- group: start
  title: ''
  type: Signup
  url: https://dashboard.exa.ai
- group: start
  title: ''
  type: Sandbox
  url: https://dashboard.exa.ai/playground
- group: commercial
  title: ''
  type: Pricing
  url: https://exa.ai/pricing
- group: operate
  title: ''
  type: ChangeLog
  url: https://exa.ai/changelog
- group: company
  title: ''
  type: Blog
  url: https://exa.ai/blog
- group: operate
  title: ''
  type: StatusPage
  url: https://status.exa.ai
- group: commercial
  title: ''
  type: TermsOfService
  url: https://exa.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://exa.ai/privacy
- group: operate
  title: ''
  type: Support
  url: https://exa.ai/contact
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/exa-ai
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/exa-labs
- group: build
  title: Python SDK
  type: SDKs
  url: https://github.com/exa-labs/exa-py
- group: build
  title: JavaScript / TypeScript SDK
  type: SDKs
  url: https://github.com/exa-labs/exa-js
- group: build
  title: Exa MCP Server
  type: Tools
  url: https://github.com/exa-labs/exa-mcp-server
- group: build
  title: Websets MCP Server
  type: Tools
  url: https://github.com/exa-labs/websets-mcp-server
- group: build
  title: Zed Exa MCP Extension
  type: Tools
  url: https://github.com/exa-labs/zed-exa-mcp-extension
- group: build
  title: Exa for Google Sheets
  type: Tools
  url: https://github.com/exa-labs/exa-for-sheets
- group: build
  title: Exa n8n Integration
  type: Tools
  url: https://github.com/exa-labs/n8n-integration
- group: build
  title: Exa Hallucination Detector
  type: CodeExamples
  url: https://github.com/exa-labs/exa-hallucination-detector
- group: build
  title: Company Researcher
  type: CodeExamples
  url: https://github.com/exa-labs/company-researcher
- group: build
  title: Exa + DeepSeek R1 Chat
  type: CodeExamples
  url: https://github.com/exa-labs/exa-deepseek-chat
- group: build
  title: Exa + OpenAI o3-mini Chat
  type: CodeExamples
  url: https://github.com/exa-labs/exa-o3mini-chat
- group: build
  title: Exa Answer Chat App
  type: CodeExamples
  url: https://github.com/exa-labs/answer-chat-app
- group: build
  title: JFK Files Chat
  type: CodeExamples
  url: https://github.com/exa-labs/jfk-files-app
- group: build
  title: Research Paper App
  type: CodeExamples
  url: https://github.com/exa-labs/research-paper-app
- group: build
  title: Websets News Monitor
  type: CodeExamples
  url: https://github.com/exa-labs/websets-news-monitor
- group: docs
  title: ''
  type: OpenAPI
  url: https://exa.ai/docs/exa-spec.json
- group: docs
  title: ''
  type: OpenAPI
  url: https://exa.ai/docs/team-management-spec.yaml
- group: commercial
  href: https://artifacts.apis.io/exa-ai/plans/exa-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/exa-ai-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/exa-ai/rate-limits/exa-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/exa-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/exa-ai/finops/exa-ai-finops.yml
  title: ''
  type: FinOps
  url: finops/exa-ai-finops.yml
- group: other
  href: https://artifacts.apis.io/exa-ai/privacy/exa-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/exa-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/exa-ai/compliance/exa-ai-compliance.yml
  title: ''
  type: Attestations
  url: compliance/exa-ai-compliance.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://www.exa.ai/.well-known/agent-skills/index.json
created: '2026-05-25T00:00:00.000Z'
description: Exa is a web search API and AI research platform built specifically for LLMs and agents — semantic and keyword search across the open web with token-efficient highlights, structured outputs, sub-200ms latency tiers, and verticals for code, companies, news, people, research, and financials. The platform pairs the core Search, Contents, and Answer endpoints with Research (asynchronous deep research), Agent (managed multi-step agents at four effort modes), Monitors (scheduled searches with webhooks), and Websets (curated, enrichable result collections). Customers include Cognition (Devin), HubSpot, Monday, Databricks, AWS, and Cursor; Exa raised a $250M Series C to build the search engine for AIs. Open SDKs in Python and JavaScript, an MCP server, Google Sheets and n8n integrations, and a free tier of 1,000 requests/month round out the surface.
features:
- Neural and keyword web search built specifically for LLMs and agents
- Token-efficient highlights — claimed ~90% reduction in LLM context cost vs full page text
- Latency tiers — fast (~180ms), auto (~1s), deep (~10s)
- Verticals — Code, Companies, News, People, Research, Financials
- Structured outputs with web-grounded citations
- Contents API for full-page text, summaries, highlights, and subpages
- Answer endpoint — LLM-grounded answers with sources, streaming optional
- Research API — asynchronous deep-research tasks
- Agent API — managed research agents with low/medium/high/x-high effort modes
- Monitors API — scheduled searches with webhook notifications
- Websets — curated, enrichable result collections with imports and webhooks
- Webhooks for Webset events, enrichments, monitor runs, and agent runs
- Team Management API with per-key rate limits, budgets, and usage reporting
- Official SDKs in Python (exa-py) and JavaScript / TypeScript (exa-js)
- Exa MCP server and Websets MCP server for agent tool integration
- n8n node, Google Sheets extension, Zed editor extension
- Free tier — 1,000 requests/month
- Pay-as-you-go from $7 per 1,000 search requests; $1 per 1,000 content pages
- $1,000 startup/education grant program
finops:
- has_sources: true
  method: derived
  name: Exa Finops
  primary_unit: 1k requests
  service_category: ''
  slug: exa-ai-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/exa-ai.png
json_schemas:
- name: BatchList
  property_count: 4
  slug: exa-ai-batch-list
- name: Batch
  property_count: 9
  slug: exa-ai-batch
- name: CreateBatchRequest
  property_count: 2
  slug: exa-ai-create-batch-request
- name: DeletedBatch
  property_count: 3
  slug: exa-ai-deleted-batch
- name: FindSimilarRequest
  property_count: 13
  slug: exa-ai-find-similar-request
- name: FindSimilarResponse
  property_count: 5
  slug: exa-ai-find-similar-response
- name: Exa Search Result
  property_count: 13
  slug: exa-search-result
- name: Exa Webset Item
  property_count: 9
  slug: exa-webset-item
jsonld:
- class_count: 0
  name: Exa Ai Context
  property_count: 12
  slug: exa-ai-context
layout: provider
mcp_servers:
- description: Exa operates an official remote MCP server at https://mcp.exa.ai/mcp. It runs a free, rate-limited tier with no auth; paid/agent tools authenticate with an Exa API key (x-api-key header) or OAuth. The
  name: Exa MCP Server
  slug: exa
modified: '2026-06-20'
name: Exa
nav: Providers
network: true
overview: 'Exa publishes 8 API contracts, indexed on the [APIs.io](https://apis.io/) network as 21 APIs, including Agent API, Answer API, Contents API, and 18 more. Tagged areas include Artificial Intelligence, Search, Web Search, Neural Search, and LLM.


  The Exa catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 2 Spectral governance rulesets.


  Exa''s developer surface includes authentication, changelog, developer portal, documentation, getting-started guide, signup flow, sandbox, and 78 more developer resources.'
plans:
- name: Exa Plans Pricing
  plan_count: 19
  slug: exa-ai-plans-pricing
- name: Exa Price Estimates
  plan_count: 0
  slug: exa-ai-price-estimates
random_paper: 5
rate_limits:
- limit_count: 6
  name: Exa Rate Limits
  slug: exa-ai-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Exa — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: exa-ai-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: Exa API Rules
  rule_count: 59
  severity_counts:
    error: 40
    hint: 0
    info: 5
    warn: 14
  slug: exa-ai-rules
score:
  band: exemplar
  composite: 70.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.7
      facet: regulatory
      mean: 15.1
      score: 33.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 68.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 70.81
  coverage:
    artifact_dirs: 45
    catalog_earned: 80.8
    catalog_earned_first_party: 12.0
    catalog_gap: 34.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 89.4
    contract_governance: 35.6
    contract_quality: 82.0
    developer_ergonomics: 50.6
    discoverability: 80.0
    operational_transparency: 61.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 70.8
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 95.2
      total: 21
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 33.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/exa-ai/exa-ai-2026-06-20T180928.png
security:
- kind: authentication
  name: Exa Authentication
  slug: exa-ai-authentication
  summary_line: apiKey/http · 2 schemes
- kind: domain-security
  name: Exa Domain Security
  slug: exa-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Exa Vulnerability Disclosure
  slug: exa-ai-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Exa Trust Center
  slug: exa-ai-trust-center
  summary_line: 'SOC 2 Type II (certified): Announced 2026; previously SOC 2 Type I (2024)., HIPAA (availability: Enterprise plans): Available on request via sales@exa.ai., GDPR: Data Processing Agreement available via the trust center.'
skill_count: 5
skills:
- name: exa-ai-batch-workflow
  slug: exa-ai-batch-workflow
  url: https://artifacts.apis.io/exa-ai/skills/exa-ai-batch-workflow.md
- name: exa-ai-imports-create-and-retrieve
  slug: exa-ai-imports-create-and-retrieve
  url: https://artifacts.apis.io/exa-ai/skills/exa-ai-imports-create-and-retrieve.md
- name: exa-ai-searches-workflow
  slug: exa-ai-searches-workflow
  url: https://artifacts.apis.io/exa-ai/skills/exa-ai-searches-workflow.md
- name: exa-ai-webhooks-create-and-manage
  slug: exa-ai-webhooks-create-and-manage
  url: https://artifacts.apis.io/exa-ai/skills/exa-ai-webhooks-create-and-manage.md
- name: exa-ai-websets-create-and-retrieve
  slug: exa-ai-websets-create-and-retrieve
  url: https://artifacts.apis.io/exa-ai/skills/exa-ai-websets-create-and-retrieve.md
slug: exa-ai
tags:
- Artificial Intelligence
- Search
- Web Search
- Neural Search
- LLM
- Agents
- Research
- Websets
website: https://www.exa.ai/
---
