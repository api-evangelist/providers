---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Layven API (no public documentation)
  name: Layven API
  slug: layven-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/layven-io/llms/layven-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/layven-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/layven-io/well-known/layven-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/layven-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/layven-io/hosts/layven-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/layven-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/layven-io/vendors/layven-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/layven-io-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://layven.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://layven.io/privacy
- group: start
  title: ''
  type: Login
  url: https://layven.io/login
- group: auth
  href: https://artifacts.apis.io/layven-io/security/layven-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/layven-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://layven.io/
coverage:
  checked: '2026-11-15'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found on the API host despite probing common spec locations.
  evidence:
  - status: 404
    url: https://api.layven.io/openapi.json
  - status: 404
    url: https://api.layven.io/openapi.yaml
  - status: 404
    url: https://api.layven.io/swagger.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-15'
description: Layven provides a shared drive for AI agents, enabling them to read and write the same files with versioned undo capabilities. The platform supports agents like Claude, ChatGPT, and Gemini, offering secure, signed writes, collaborative workspaces, and full version history. It includes a flat‑rate pricing model with free tier, and features such as connector guides, knowledge base, and privacy‑focused data handling. Layven aims to simplify AI‑agent collaboration across teams, providing a unified storage and activity log for all agent interactions.
image: https://layven.io/layven-og-image.png
layout: provider
modified: '2026-11-15'
name: Layven
nav: Providers
network: true
overview: Layven is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Collaboration, Storage, Version Control, and Agent Platform.
random_paper: 36
score:
  band: emerging
  composite: 12.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 15.1
      score: 13.1
      weight: 0.15
    base: 12.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.56
  coverage:
    artifact_dirs: 10
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 73.2
    operational_transparency: 0.0
  previous_composite: 12.6
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/layven-io/layven-io-2026-12-08T224058.png
security:
- kind: domain-security
  name: Layven Domain Security
  slug: layven-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: layven-io
tags:
- Artificial Intelligence
- Collaboration
- Storage
- Version Control
- Agent Platform
website: https://layven.io/
---
