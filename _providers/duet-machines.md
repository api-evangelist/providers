---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 37.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 125
  human_in_the_loop: 4
  name: Duet Machines Agentic Access
  operation_count: 240
  slug: duet-machines-agentic-access
  summary_line: 240 operations · 125 acting · 4 human-in-the-loop
api_count: 2
apis:
- description: Remote MCP server that Claude, ChatGPT, Cursor and other MCP clients sign in to as the user. The endpoint answers anonymous requests with 401 and a WWW-Authenticate Bearer challenge (scopes read, writ
  name: Duet MCP Server
  slug: duet-mcp-server
- baseURL: https://app.duetmachines.com
  baseurl_source: declared
  description: The agent API from Duet Machines, for agent.
  name: Duet Machines Agent API
  slug: duet-machines-agent-api
- baseURL: https://app.duetmachines.com
  baseurl_source: declared
  description: The agent sessions API from Duet Machines, for agent sessions.
  name: Duet Machines agent sessions API
  slug: duet-machines-agent-sessions-api
- baseURL: https://app.duetmachines.com
  baseurl_source: declared
  description: The audit API from Duet Machines, for audit.
  name: Duet Machines Audit API
  slug: duet-machines-audit-api
- baseURL: https://app.duetmachines.com
  baseurl_source: declared
  description: The auth API from Duet Machines, for auth.
  name: Duet Machines Auth API
  slug: duet-machines-auth-api
- baseURL: https://app.duetmachines.com
  baseurl_source: declared
  description: The companies API from Duet Machines, for companies.
  name: Duet Machines Companies API
  slug: duet-machines-companies-api
- baseURL: https://app.duetmachines.com
  baseurl_source: declared
  description: The connections API from Duet Machines, for connections.
  name: Duet Machines Connections API
  slug: duet-machines-connections-api
- baseURL: https://app.duetmachines.com
  baseurl_source: declared
  description: The entities API from Duet Machines, for entities.
  name: Duet Machines Entities API
  slug: duet-machines-entities-api
- baseURL: https://app.duetmachines.com
  baseurl_source: declared
  description: The groups API from Duet Machines, for groups.
  name: Duet Machines Groups API
  slug: duet-machines-groups-api
- baseURL: https://app.duetmachines.com
  baseurl_source: declared
  description: The instructions API from Duet Machines, for instructions.
  name: Duet Machines Instructions API
  slug: duet-machines-instructions-api
- baseURL: https://app.duetmachines.com
  baseurl_source: declared
  description: The market API from Duet Machines, for market.
  name: Duet Machines Market API
  slug: duet-machines-market-api
- baseURL: https://app.duetmachines.com
  baseurl_source: declared
  description: The members API from Duet Machines, for members.
  name: Duet Machines Members API
  slug: duet-machines-members-api
- baseURL: https://app.duetmachines.com
  baseurl_source: declared
  description: The memory API from Duet Machines, for memory.
  name: Duet Machines Memory API
  slug: duet-machines-memory-api
- baseURL: https://app.duetmachines.com
  baseurl_source: declared
  description: The oauth API from Duet Machines, for oauth.
  name: Duet Machines OAuth API
  slug: duet-machines-oauth-api
- baseURL: https://app.duetmachines.com
  baseurl_source: declared
  description: The read API from Duet Machines, for read.
  name: Duet Machines Read API
  slug: duet-machines-read-api
- baseURL: https://app.duetmachines.com
  baseurl_source: declared
  description: The recordings API from Duet Machines, for recordings.
  name: Duet Machines Recordings API
  slug: duet-machines-recordings-api
- baseURL: https://app.duetmachines.com
  baseurl_source: declared
  description: The roi API from Duet Machines, for roi.
  name: Duet Machines Roi API
  slug: duet-machines-roi-api
- baseURL: https://app.duetmachines.com
  baseurl_source: declared
  description: The runtime API from Duet Machines, for runtime.
  name: Duet Machines Runtime API
  slug: duet-machines-runtime-api
- baseURL: https://app.duetmachines.com
  baseurl_source: declared
  description: The shadow API from Duet Machines, for shadow.
  name: Duet Machines Shadow API
  slug: duet-machines-shadow-api
- baseURL: https://app.duetmachines.com
  baseurl_source: declared
  description: The skills API from Duet Machines, for skills.
  name: Duet Machines Skills API
  slug: duet-machines-skills-api
- baseURL: https://app.duetmachines.com
  baseurl_source: declared
  description: The slack API from Duet Machines, for slack.
  name: Duet Machines Slack API
  slug: duet-machines-slack-api
- baseURL: https://app.duetmachines.com
  baseurl_source: declared
  description: The status API from Duet Machines, for status.
  name: Duet Machines Status API
  slug: duet-machines-status-api
- baseURL: https://app.duetmachines.com
  baseurl_source: declared
  description: The ui-programs API from Duet Machines, for ui-programs.
  name: Duet Machines UI Programs API
  slug: duet-machines-ui-programs-api
- baseURL: https://app.duetmachines.com
  baseurl_source: declared
  description: The web apps API from Duet Machines, for web apps.
  name: Duet Machines web apps API
  slug: duet-machines-web-apps-api
- baseURL: https://app.duetmachines.com
  baseurl_source: declared
  description: The webhooks API from Duet Machines, for webhooks.
  name: Duet Machines Webhooks API
  slug: duet-machines-webhooks-api
- baseURL: https://app.duetmachines.com
  baseurl_source: declared
  description: The workflows API from Duet Machines, for workflows.
  name: Duet Machines Workflows API
  slug: duet-machines-workflows-api
- baseURL: https://app.duetmachines.com
  baseurl_source: declared
  description: The workspace API from Duet Machines, for workspace.
  name: Duet Machines Workspace API
  slug: duet-machines-workspace-api
- baseURL: https://app.duetmachines.com
  baseurl_source: declared
  description: The write API from Duet Machines, for write.
  name: Duet Machines Write API
  slug: duet-machines-write-api
artifact_total: 48
asyncapis:
- description: ''
  name: Duet Machines Webhooks
  slug: duet-machines-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/duet-machines/agentic-access/duet-machines-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/duet-machines-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/duet-machines/rules/duet-machines-rules.yml
  title: ''
  type: Spectral
  url: rules/duet-machines-rules.yml
- group: design
  href: https://artifacts.apis.io/duet-machines/json-ld/duet-machines-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/duet-machines-context.jsonld
- group: design
  href: https://artifacts.apis.io/duet-machines/vocabulary/duet-machines-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/duet-machines-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/duet-machines/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/duet-machines/asyncapi/duet-machines-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/duet-machines-webhooks.yml
- group: design
  href: https://artifacts.apis.io/duet-machines/data-model/duet-machines-data-model.yml
  title: ''
  type: DataModel
  url: data-model/duet-machines-data-model.yml
- group: design
  href: https://artifacts.apis.io/duet-machines/conventions/duet-machines-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/duet-machines-conventions.yml
- group: design
  href: https://artifacts.apis.io/duet-machines/conventions/duet-machines-conventions.yml
  title: ''
  type: Conventions
  url: conventions/duet-machines-conventions.yml
- group: auth
  href: https://artifacts.apis.io/duet-machines/scopes/duet-machines-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/duet-machines-scopes.yml
- group: operate
  href: https://artifacts.apis.io/duet-machines/lifecycle/duet-machines-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/duet-machines-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/duet-machines/lifecycle/duet-machines-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/duet-machines-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/duet-machines/errors/duet-machines-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/duet-machines-error-codes.yml
- group: design
  href: https://artifacts.apis.io/duet-machines/errors/duet-machines-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/duet-machines-problem-types.yml
- group: design
  href: https://artifacts.apis.io/duet-machines/conformance/duet-machines-conformance.yml
  title: ''
  type: Conformance
  url: conformance/duet-machines-conformance.yml
- group: other
  href: https://artifacts.apis.io/duet-machines/overlays/duet-machines-agent-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/duet-machines-agent-overlay.yaml
- group: other
  href: https://artifacts.apis.io/duet-machines/hosts/duet-machines-hosts.yml
  title: ''
  type: Hosts
  url: hosts/duet-machines-hosts.yml
- group: build
  href: https://artifacts.apis.io/duet-machines/integrations/duet-machines-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/duet-machines-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/duet-machines/vendors/duet-machines-vendors.yml
  title: ''
  type: Vendors
  url: vendors/duet-machines-vendors.yml
- group: build
  href: https://artifacts.apis.io/duet-machines/packages/duet-machines-packages.yml
  title: ''
  type: SDKs
  url: packages/duet-machines-packages.yml
- group: build
  href: https://artifacts.apis.io/duet-machines/packages/duet-machines-packages.yml
  title: ''
  type: Packages
  url: packages/duet-machines-packages.yml
- group: auth
  href: https://artifacts.apis.io/duet-machines/authentication/duet-machines-authentication.yml
  title: ''
  type: Authentication
  url: authentication/duet-machines-authentication.yml
- group: auth
  href: https://artifacts.apis.io/duet-machines/security/duet-machines-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/duet-machines-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://duetmachines.com
- group: start
  title: ''
  type: Login
  url: https://app.duetmachines.com/login
- group: start
  title: IT setup guide
  type: GettingStarted
  url: https://app.duetmachines.com/it-setup
- group: auth
  title: ''
  type: TrustCenter
  url: https://app.duetmachines.com/trust
- group: commercial
  title: ''
  type: TermsOfService
  url: https://app.duetmachines.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://app.duetmachines.com/privacy
created: '2026-12-15'
description: 'Duet Machines is a Y Combinator-backed company building Duet. On duetmachines.com it describes Duet as a way to "turn your company into a model factory": Duet trains a model on an agent''s production work, proves it on the customer''s traffic against their experts'' graders, and moves customers to it one gate at a time. Its app at app.duetmachines.com presents Duet as "your company''s second brain". It reads connected email, meetings, Slack and docs (Gmail, Calendar, Drive, Slack, Notion, meeting notes and more), records commitments, decisions and facts with their sources, and answers people or their AI tools. Duet is an MCP server that Claude, ChatGPT, Cursor and other MCP clients sign in to as the user, with permissions respected and calls logged. It is in early access.'
image: https://duetmachines.com/og.png
json_schemas:
- name: AgentDetail
  property_count: 18
  slug: duet-machines-agent-detail
- name: Agent
  property_count: 16
  slug: duet-machines-agent
- name: ConnectionView
  property_count: 17
  slug: duet-machines-connection-view
- name: ProviderView
  property_count: 14
  slug: duet-machines-provider-view
- name: SourceDetail
  property_count: 21
  slug: duet-machines-source-detail
- name: SyncProgress
  property_count: 15
  slug: duet-machines-sync-progress
jsonld:
- class_count: 120
  name: Duet Machines Context
  property_count: 298
  slug: duet-machines-context
layout: provider
mcp_servers:
- description: ''
  name: Duet Machines MCP Server
  slug: mcp
modified: '2026-12-15'
name: Duet Machines
nav: Providers
network: true
overview: 'Duet Machines publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 28 APIs, including Agent API, agent sessions API, Audit API, and 25 more. Tagged areas include Company, Artificial Intelligence, AI Agents, Knowledge Management, and MCP.


  The Duet Machines catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Duet Machines'' developer surface includes authentication, getting-started guide, and 27 more developer resources.'
plans:
- name: Duet Machines Plans Pricing
  plan_count: 0
  slug: duet-machines-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 0
  name: Duet Machines Rate Limits
  slug: duet-machines-rate-limits
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: Duet Machines API Rules
  rule_count: 52
  severity_counts:
    error: 36
    hint: 0
    info: 1
    warn: 15
  slug: duet-machines-rules
scopes:
- name: Duet Machines Scopes
  scope_count: 3
  slug: duet-machines-scopes
  summary_line: 3 scopes
score:
  band: developing
  composite: 48.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.52
      facet: regulatory
      mean: 15.1
      score: 31.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 46.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.21
  coverage:
    artifact_dirs: 27
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -4.1
  facets:
    access_clarity: 34.0
    contract_governance: 35.6
    contract_quality: 73.5
    developer_ergonomics: 41.3
    discoverability: 68.3
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 52.3
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 27
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 31.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Duet Machines Authentication
  slug: duet-machines-authentication
  summary_line: apiKey/http/oauth2 · 3 schemes
- kind: domain-security
  name: Duet Machines Domain Security
  slug: duet-machines-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: brief-on-an-entity
  slug: duet-machines-brief-on-an-entity
  url: https://artifacts.apis.io/duet-machines/skills/duet-machines-brief-on-an-entity.md
- name: record-a-decision-or-fact
  slug: duet-machines-record-a-decision-or-fact
  url: https://artifacts.apis.io/duet-machines/skills/duet-machines-record-a-decision-or-fact.md
- name: search-and-cite-memory
  slug: duet-machines-search-and-cite-memory
  url: https://artifacts.apis.io/duet-machines/skills/duet-machines-search-and-cite-memory.md
- name: track-a-commitment
  slug: duet-machines-track-a-commitment
  url: https://artifacts.apis.io/duet-machines/skills/duet-machines-track-a-commitment.md
slug: duet-machines
tags:
- Company
- Artificial Intelligence
- AI Agents
- Knowledge Management
- MCP
- Model Training
- Enterprise Search
website: https://duetmachines.com
---
