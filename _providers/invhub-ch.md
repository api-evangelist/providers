---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: conformant
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 10.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'The official InvHub A2A (Agent-to-Agent) agent, reachable over JSON-RPC 2.0 and REST over HTTPS. It answers questions about InvHub features, pricing, API and integration and onboarding, takes contact '
  name: InvHub Assistant A2A Agent
  slug: invhub-a2a-agent
artifact_total: 5
common:
- group: operate
  href: https://artifacts.apis.io/invhub-ch/rate-limits/invhub-ch-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/invhub-ch-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/invhub-ch/plans/invhub-ch-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/invhub-ch-plans-pricing.yml
- group: start
  href: https://artifacts.apis.io/invhub-ch/sandbox/invhub-ch-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/invhub-ch-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/invhub-ch/authentication/invhub-ch-authentication.yml
  title: ''
  type: Authentication
  url: authentication/invhub-ch-authentication.yml
- group: agent
  href: https://artifacts.apis.io/invhub-ch/llms/invhub-ch-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/invhub-ch-llms.txt
- group: other
  href: https://artifacts.apis.io/invhub-ch/a2a/invhub-ch-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/invhub-ch-a2a.yml
- group: other
  href: https://artifacts.apis.io/invhub-ch/hosts/invhub-ch-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/invhub-ch-hosts.yml
- group: build
  href: https://artifacts.apis.io/invhub-ch/integrations/invhub-ch-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/invhub-ch-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/invhub-ch/vendors/invhub-ch-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/invhub-ch-vendors.yml
- group: auth
  href: https://artifacts.apis.io/invhub-ch/security/invhub-ch-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/invhub-ch-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://invhub.ch/
- group: docs
  title: ''
  type: Documentation
  url: https://invhub.ch/a2a-docs.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://invhub.ch/datenschutz.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://invhub.ch/agb.html
- group: commercial
  title: ''
  type: Pricing
  url: https://invhub.ch/#preise
- group: operate
  title: ''
  type: Roadmap
  url: https://invhub.ch/#roadmap
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://invhub.ch/datenschutz.html
- group: other
  title: ''
  type: DataResidency
  url: https://invhub.ch/datenschutz.html
- group: operate
  title: ''
  type: IncidentNotification
  url: https://invhub.ch/agb.html
- group: other
  title: ''
  type: ExitAssistance
  url: https://invhub.ch/agb.html
created: '2026-12-23'
description: InvHub is a simple warehouse management system (WMS) for Swiss SMEs and startups, built and operated by Tell a Friend Pascucci in St. Gallen. It covers multi-site stock, smartphone barcode scanning, pick lists, purchase orders and reporting, runs each customer in an isolated container hosted in the EU, and exposes a REST API with read/write tokens, event webhooks and an MCP endpoint to customers. Publicly, it runs the InvHub Assistant, an A2A protocol agent that answers product, pricing and integration questions and books demos.
image: https://invhub.ch/favicon.svg
layout: provider
modified: '2026-12-23'
name: InvHub
nav: Providers
network: true
overview: 'InvHub is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Warehouse Management, Inventory, Logistics, and Barcodes.


  InvHub''s developer surface includes sandbox, authentication, documentation, pricing, and 16 more developer resources.'
plans:
- name: InvHub Plans Pricing
  plan_count: 3
  slug: invhub-ch-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 4
  name: InvHub Rate Limits
  slug: invhub-ch-rate-limits
score:
  band: thin
  composite: 30.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.57
      facet: regulatory
      mean: 15.1
      score: 32.2
      weight: 0.15
    base: 27.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.01
  coverage:
    artifact_dirs: 12
    catalog_earned: 61.0
    catalog_earned_first_party: 24.0
    catalog_gap: 54.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 73.2
    operational_transparency: 33.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: InvHub Authentication
  slug: invhub-ch-authentication
  summary_line: 4 schemes
- kind: domain-security
  name: InvHub Domain Security
  slug: invhub-ch-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: invhub-ch
tags:
- Company
- Warehouse Management
- Inventory
- Logistics
- Barcodes
- A2A
- Agents
- Software-as-a-Service
- Switzerland
website: https://invhub.ch/
---
