---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 43.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 24
  human_in_the_loop: 0
  name: Freshservice Agentic Access
  operation_count: 40
  slug: freshservice-agentic-access
  summary_line: 40 operations · 24 acting
api_count: 1
apis:
- description: REST API providing JSON-over-HTTP access to tickets, conversations, problems, changes, releases, assets, software, agents, requesters, groups, the service catalog, and approvals. Uses HTTP Basic authe
  name: Freshservice API v2
  slug: itsm-api
- baseURL: https://<domain>.freshservice.com/api/v2
  baseurl_source: declared
  description: The Agents API from Freshservice — 2 operation(s) for agents.
  name: Freshservice Agents API
  phrasing_intents:
  - id: listAgents
    intent: List agents
    question: Who are the agents in our Freshservice account?
  - id: createAgent
    intent: Create an agent
    question: How do I add a new agent to Freshservice?
  - id: getAgent
    intent: Get an agent
    question: What are the details of one agent?
  - id: updateAgent
    intent: Update an agent
    question: How do I change an agent's details?
  - id: deleteAgent
    intent: Delete an agent
    question: How do I remove an agent from the account?
  phrasing_ops: 5
  slug: freshservice-agents-api
- baseURL: https://<domain>.freshservice.com/api/v2
  baseurl_source: declared
  description: The Assets API from Freshservice — 2 operation(s) for assets.
  name: Freshservice Assets API
  phrasing_intents:
  - id: listAssets
    intent: List assets
    question: What assets are tracked in our IT inventory?
  - id: createAsset
    intent: Create an asset
    question: How do I add a new laptop to the asset register?
  - id: getAsset
    intent: Get an asset
    question: How do I look up one asset by ID?
  - id: updateAsset
    intent: Update an asset
    question: How do I change the location of an asset?
  - id: deleteAsset
    intent: Delete an asset
    question: How do I remove an asset from the inventory?
  phrasing_ops: 5
  slug: freshservice-assets-api
- baseURL: https://<domain>.freshservice.com/api/v2
  baseurl_source: declared
  description: The Changes API from Freshservice — 2 operation(s) for changes.
  name: Freshservice Changes API
  phrasing_intents:
  - id: listChanges
    intent: List changes
    question: What changes are open in our IT service management system?
  - id: createChange
    intent: Create a change
    question: How do I log a new change in Freshservice?
  - id: getChange
    intent: Get a change
    question: What is the status of a specific change?
  - id: updateChange
    intent: Update a change
    question: How do I update an existing change?
  - id: deleteChange
    intent: Delete a change
    question: Can I delete a change request?
  phrasing_ops: 5
  slug: freshservice-changes-api
- baseURL: https://<domain>.freshservice.com/api/v2
  baseurl_source: declared
  description: The Groups API from Freshservice — 2 operation(s) for groups.
  name: Freshservice Groups API
  phrasing_intents:
  - id: listAgentGroups
    intent: List agent groups
    question: Which agent groups exist in my Freshservice account?
  - id: createAgentGroup
    intent: Create an agent group
    question: How do I create a new group of agents for routing tickets?
  - id: getAgentGroup
    intent: Get an agent group
    question: What are the details of one agent group?
  - id: updateAgentGroup
    intent: Update an agent group
    question: How do I rename or reconfigure an existing agent group?
  - id: deleteAgentGroup
    intent: Delete an agent group
    question: How do I remove an agent group I no longer use?
  phrasing_ops: 5
  slug: freshservice-groups-api
- baseURL: https://<domain>.freshservice.com/api/v2
  baseurl_source: declared
  description: The Problems API from Freshservice — 2 operation(s) for problems.
  name: Freshservice Problems API
  phrasing_intents:
  - id: listProblems
    intent: List problems
    question: What problems are open in our ITSM system?
  - id: createProblem
    intent: Create a problem
    question: How do I log a new problem in Freshservice?
  - id: getProblem
    intent: Get a problem
    question: What details are recorded for a specific problem?
  - id: updateProblem
    intent: Update a problem
    question: Can I change the details of an existing problem?
  - id: deleteProblem
    intent: Delete a problem
    question: Can I delete a problem record?
  phrasing_ops: 5
  slug: freshservice-problems-api
- baseURL: https://<domain>.freshservice.com/api/v2
  baseurl_source: declared
  description: The Releases API from Freshservice — 2 operation(s) for releases.
  name: Freshservice Releases API
  phrasing_intents:
  - id: listReleases
    intent: List releases
    question: Which releases have been planned or deployed in Freshservice?
  - id: createRelease
    intent: Create a release
    question: How do I add a new release to the release calendar?
  - id: getRelease
    intent: Get a release
    question: What are the details of a specific release?
  - id: updateRelease
    intent: Update a release
    question: How do I change the date or status of an existing release?
  - id: deleteRelease
    intent: Delete a release
    question: How do I remove a release from the release calendar?
  phrasing_ops: 5
  slug: freshservice-releases-api
- baseURL: https://<domain>.freshservice.com/api/v2
  baseurl_source: declared
  description: The Requesters API from Freshservice — 2 operation(s) for requesters.
  name: Freshservice Requesters API
  phrasing_intents:
  - id: listRequesters
    intent: List requesters
    question: Who are the requesters in my Freshservice account?
  - id: createRequester
    intent: Create a requester
    question: How do I add a new user as a requester?
  - id: getRequester
    intent: Get a requester
    question: How do I look up one requester's details?
  - id: updateRequester
    intent: Update a requester
    question: How do I change a requester's details?
  - id: deleteRequester
    intent: Delete a requester
    question: How do I remove a requester from the account?
  phrasing_ops: 5
  slug: freshservice-requesters-api
- baseURL: https://<domain>.freshservice.com/api/v2
  baseurl_source: declared
  description: The Tickets API from Freshservice — 2 operation(s) for tickets.
  name: Freshservice Tickets API
  phrasing_intents:
  - id: listTickets
    intent: List tickets
    question: Which tickets have been opened in Freshservice?
  - id: createTicket
    intent: Create a ticket
    question: How do I open a new ticket for a user?
  - id: getTicket
    intent: Get a ticket
    question: What are the details of one ticket?
  - id: updateTicket
    intent: Update a ticket
    question: How do I change the details of an existing ticket?
  - id: deleteTicket
    intent: Delete a ticket
    question: How do I delete a ticket?
  phrasing_ops: 5
  slug: freshservice-tickets-api
artifact_total: 25
collections:
- collection_type: open
  name: Freshservice API v2 Agents API
  slug: open-freshservice-agents-api
- collection_type: open
  name: Freshservice API v2 Agents Assets API
  slug: open-freshservice-assets-api
- collection_type: open
  name: Freshservice API v2 Agents Changes API
  slug: open-freshservice-changes-api
- collection_type: open
  name: Freshservice API v2 Agents Groups API
  slug: open-freshservice-groups-api
- collection_type: open
  name: Freshservice API v2 Agents Problems API
  slug: open-freshservice-problems-api
- collection_type: open
  name: Freshservice API v2 Agents Releases API
  slug: open-freshservice-releases-api
- collection_type: open
  name: Freshservice API v2 Agents Requesters API
  slug: open-freshservice-requesters-api
- collection_type: open
  name: Freshservice API v2 Agents Tickets API
  slug: open-freshservice-tickets-api
- collection_type: open
  name: Freshservice API v2
  slug: open-freshservice
common:
- group: other
  href: https://artifacts.apis.io/freshservice/capabilities/freshservice-capability-edges.yml
  title: Freshservice Business Capability Map
  type: CapabilityMap
  url: capabilities/freshservice-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/freshservice/agentic-access/freshservice-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/freshservice-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/freshservice/security/freshservice-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/freshservice-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/freshservice/security/freshservice-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/freshservice-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/freshservice/security/freshservice-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/freshservice-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/freshservice/authentication/freshservice-authentication.yml
  title: ''
  type: Authentication
  url: authentication/freshservice-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/freshworks
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/freshservice
- group: company
  title: ''
  type: Website
  url: https://www.freshworks.com/freshservice/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.freshservice.com/
- group: docs
  title: ''
  type: Documentation
  url: https://api.freshservice.com/
- group: start
  title: ''
  type: Signup
  url: https://www.freshworks.com/freshservice/signup/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.freshworks.com/freshservice/pricing/
- group: operate
  title: ''
  type: Support
  url: https://support.freshservice.com/
created: '2026-05-11'
description: Freshservice is Freshworks' cloud-based IT service management (ITSM) and enterprise service management platform, covering ticketing, problem, change and release management, asset and configuration management, and a self-service portal. The Freshservice REST API provides JSON-over-HTTP access to tickets, problems, changes, assets, agents, requesters, and the service catalog for ITSM automation and integration.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/freshservice.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.freshservice.com over HTTP.
  name: Freshservice MCP Server
  slug: freshservice
modified: '2026-05-11'
name: Freshservice
nav: Providers
network: true
overview: 'Freshservice publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Agents API, Assets API, Changes API, and 6 more. Tagged areas include ITSM, Help Desk, Ticketing, Asset Management, and Change Management.


  The Freshservice catalog on APIs.io includes 1 Spectral governance ruleset.


  Freshservice''s developer surface includes authentication, documentation, signup flow, pricing, support, and 9 more developer resources.'
random_paper: 9
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Freshservice API Rules
  rule_count: 46
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 1
  slug: freshservice-rules
score:
  band: thin
  composite: 37.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.26
      facet: regulatory
      mean: 15.1
      score: 23.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 36.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.38
  coverage:
    artifact_dirs: 14
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 13.6
    contract_quality: 55.0
    developer_ergonomics: 34.9
    discoverability: 75.0
    operational_transparency: 14.3
  previous_composite: 37.4
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/freshservice/freshservice-2026-06-20T181545.png
security:
- kind: authentication
  name: Freshservice Authentication
  slug: freshservice-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Freshservice Domain Security
  slug: freshservice-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Freshservice Vulnerability Disclosure
  slug: freshservice-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
- kind: trust-center
  name: Freshservice Trust Center
  slug: freshservice-trust-center
  summary_line: SOC 2, ISO 27001, CSA STAR
slug: freshservice
tags:
- ITSM
- Help Desk
- Ticketing
- Asset Management
- Change Management
- Freshworks
website: https://www.freshworks.com/freshservice/
---
