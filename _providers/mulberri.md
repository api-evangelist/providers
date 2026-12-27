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
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Mulberri provides a procurement and payments platform for private equity portfolio companies, offering master vendor services, strategic sourcing, spend analytics, and ERP integration.
  name: Mulberri API
  slug: mulberri-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/mulberri/llms/mulberri-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mulberri-llms.txt
- group: other
  href: https://artifacts.apis.io/mulberri/hosts/mulberri-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mulberri-hosts.yml
- group: other
  href: https://artifacts.apis.io/mulberri/vendors/mulberri-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mulberri-vendors.yml
- group: auth
  href: https://artifacts.apis.io/mulberri/security/mulberri-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mulberri-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mulberri.com/
coverage:
  checked: '2026-12-16'
  detail: OpenAPI spec not found at https://api.mulberri.com/openapi.json (connection error)
  evidence:
  - status: error
    url: https://api.mulberri.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-16'
description: Mulberri provides a procurement and payments platform tailored for private equity portfolio companies. It offers master vendor services, strategic sourcing, spend analytics, and integration with ERP systems, enabling firms to consolidate supplier management, achieve cost savings, and accelerate value creation across their holdings.
image: https://mulberri.com/wp-content/uploads/2025/11/Mulberri-Digital-Group-Procurement-Platform.png
layout: provider
modified: '2026-12-16'
name: Mulberri
nav: Providers
network: true
overview: Mulberri is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Procurement, Spend Management, Private Equity, Payments, and Vendor Management.
random_paper: 26
score:
  band: minimal
  composite: 3.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.55
      facet: regulatory
      mean: 19.5
      score: 2.5
      weight: 0.15
    base: 6.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.88
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 3.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 2.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Mulberri Domain Security
  slug: mulberri-domain-security
  summary_line: TLSv1.3 · HSTS
slug: mulberri
tags:
- Procurement
- Spend Management
- Private Equity
- Payments
- Vendor Management
- Strategic Sourcing
website: https://mulberri.com/
---
