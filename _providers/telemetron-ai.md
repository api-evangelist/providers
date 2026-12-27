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
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: Telemetron Agentic Access
  operation_count: 10
  slug: telemetron-ai-agentic-access
  summary_line: 10 operations · 8 acting
api_count: 4
apis:
- baseURL: https://admin.telemetron.ai/api/ext-v1
  baseurl_source: declared
  description: Create, update, and query customer records.
  name: Telemetron Customer API
  slug: telemetron-ai-customer-api
- baseURL: https://admin.telemetron.ai/api/ext-v1
  baseurl_source: declared
  description: Register and update devices; bulk-update device metadata.
  name: Telemetron Device API
  slug: telemetron-ai-device-api
- baseURL: https://admin.telemetron.ai/api/ext-v1
  baseurl_source: declared
  description: Map devices to customers for telemetry routing.
  name: Telemetron Device Assignment API
  slug: telemetron-ai-device-assignment-api
- baseURL: https://admin.telemetron.ai/api/ext-v1
  baseurl_source: declared
  description: Create support tickets.
  name: Telemetron Ticket API
  slug: telemetron-ai-ticket-api
artifact_total: 16
collections:
- collection_type: open
  name: Telemetron External API (ext-v1) Customer API
  slug: open-telemetron-ai-customer-api
- collection_type: open
  name: Telemetron External API (ext-v1) Customer Device API
  slug: open-telemetron-ai-device-api
- collection_type: open
  name: Telemetron External API (ext-v1) Customer Device Assignment API
  slug: open-telemetron-ai-device-assignment-api
- collection_type: open
  name: Telemetron External API (ext-v1) Customer Ticket API
  slug: open-telemetron-ai-ticket-api
common:
- group: other
  href: https://artifacts.apis.io/telemetron-ai/capabilities/telemetron-ai-capability-edges.yml
  title: Telemetron Business Capability Map
  type: CapabilityMap
  url: capabilities/telemetron-ai-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/telemetron-ai/overlays/telemetron-ai-ext-v1-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/telemetron-ai-ext-v1-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/telemetron-ai/agentic-access/telemetron-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/telemetron-ai-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/telemetron-ai/security/telemetron-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/telemetron-ai-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/telemetron-ai/mcp/telemetron-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/telemetron-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/telemetron-ai/llms/telemetron-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/telemetron-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/telemetron-ai/well-known/telemetron-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/telemetron-ai-well-known.yml
- group: auth
  href: https://artifacts.apis.io/telemetron-ai/authentication/telemetron-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/telemetron-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/telemetron-ai/conventions/telemetron-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/telemetron-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/telemetron-ai/conformance/telemetron-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/telemetron-ai-conformance.yml
- group: design
  href: https://artifacts.apis.io/telemetron-ai/errors/telemetron-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/telemetron-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/telemetron-ai/lifecycle/telemetron-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/telemetron-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/telemetron-ai/components/telemetron-ai-components.yml
  title: ''
  type: Components
  url: components/telemetron-ai-components.yml
- group: design
  href: https://artifacts.apis.io/telemetron-ai/data-model/telemetron-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/telemetron-ai-data-model.yml
- group: agent
  href: https://artifacts.apis.io/telemetron-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.telemetron.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.telemetron.ai/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.telemetron.ai/api-reference/introduction
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.telemetron.ai/api-reference/getting-started
- group: operate
  title: ''
  type: Support
  url: mailto:support@telemetron.ai
- group: company
  title: ''
  type: Blog
  url: https://www.telemetron.ai/blog
- group: start
  title: ''
  type: Login
  url: https://admin.telemetron.ai/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.telemetron.ai/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.telemetron.ai/privacy-policy
- group: company
  title: ''
  type: Website
  url: https://www.telemetron.ai/
- group: commercial
  href: https://artifacts.apis.io/telemetron-ai/terms/telemetron-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/telemetron-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/telemetron-ai/privacy/telemetron-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/telemetron-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/telemetron-ai/eligibility/telemetron-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/telemetron-ai-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/telemetron-ai/data-license/telemetron-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/telemetron-ai-data-license.yml
created: '2026-07-17'
description: Telemetron is an AI-powered customer support platform for hardware companies, backed by Y Combinator. It connects to IoT devices in real time, correlates device telemetry with customer records, diagnoses issues with AI, and resolves support tickets automatically. Its External API (ext-v1) lets hardware companies sync customers, devices, and ownership mappings into the platform, and an official hosted MCP server exposes org-scoped support tools (case lookup, customer search, device queries) to AI agents.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/telemetron-ai.png
layout: provider
mcp_servers:
- description: 'Telemetron operates an official hosted MCP server at https://admin.telemetron.ai/api/mcp over HTTP transport, authenticated with the organization''s API key sent as an Authorization: Bearer token. The '
  name: Telemetron MCP Server
  slug: telemetron
modified: '2026-07-21'
name: Telemetron
nav: Providers
network: true
overview: 'Telemetron is listed with 4 APIs on the [APIs.io](https://apis.io/) network, including Customer API, Device API, Device Assignment API, and 1 more. Tagged areas include Company, Artificial Intelligence, Customer Service, IoT, and Hardware.


  The Telemetron catalog on APIs.io includes 1 Spectral governance ruleset.


  Telemetron''s developer surface includes authentication, documentation, API reference, getting-started guide, support, engineering blog, and 23 more developer resources.'
random_paper: 14
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: Telemetron API Rules
  rule_count: 62
  severity_counts:
    error: 60
    hint: 0
    info: 1
    warn: 1
  slug: telemetron-ai-rules
score:
  band: thin
  composite: 33.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.66
      facet: regulatory
      mean: 15.1
      score: 19.5
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 29.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.07
  coverage:
    artifact_dirs: 29
    catalog_earned: 44.5
    catalog_earned_first_party: 0.0
    catalog_gap: 70.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 57.6
    discoverability: 80.0
    operational_transparency: 0.0
  previous_composite: 33.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 33.3
screenshot: https://apis.io/screenshots/telemetron-ai/telemetron-ai-2026-08-17T082304.png
security:
- kind: authentication
  name: Telemetron Authentication
  slug: telemetron-ai-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Telemetron Domain Security
  slug: telemetron-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: Create a support ticket for a customer
  slug: telemetron-ai-create-support-ticket
  url: https://artifacts.apis.io/telemetron-ai/skills/telemetron-ai-create-support-ticket.md
- name: Manage device metadata at fleet scale
  slug: telemetron-ai-manage-device-metadata
  url: https://artifacts.apis.io/telemetron-ai/skills/telemetron-ai-manage-device-metadata.md
- name: Sync customers and devices into Telemetron
  slug: telemetron-ai-sync-customer-device-fleet
  url: https://artifacts.apis.io/telemetron-ai/skills/telemetron-ai-sync-customer-device-fleet.md
slug: telemetron-ai
tags:
- Company
- Artificial Intelligence
- Customer Service
- IoT
- Hardware
- Telemetry
- Support Tickets
- MCP
website: https://www.telemetron.ai/
---
