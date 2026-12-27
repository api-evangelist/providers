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
- description: Provides product catalog and shopping features for the Sneaker Hub e‑commerce platform.
  name: Sneaker Hub API
  slug: sneaker-hub-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/sneaker-hub-com/llms/sneaker-hub-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sneaker-hub-com-llms.txt
- group: other
  href: https://artifacts.apis.io/sneaker-hub-com/hosts/sneaker-hub-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sneaker-hub-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/sneaker-hub-com/vendors/sneaker-hub-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sneaker-hub-com-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://sneaker-hub.com/en/guides
- group: auth
  href: https://artifacts.apis.io/sneaker-hub-com/security/sneaker-hub-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sneaker-hub-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sneaker-hub.com/
coverage:
  checked: '2026-11-25'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL spec found despite probing API host and docs pages.
  evidence:
  - status: 0
    url: https://api.sneaker-hub.com/openapi.json
  - status: 405
    url: https://sneaker-hub.com/api/mcp
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-24'
description: STRIDE is an online retailer offering curated sneakers and comfortable shoes worldwide. The platform provides a catalog of hundreds of styles from major brands, detailed product photos, sizing information, and direct WhatsApp communication for personalized assistance. It supports international shipping and aims to deliver a seamless shopping experience for sneaker enthusiasts.
layout: provider
modified: '2026-11-24'
name: STRIDE
nav: Providers
network: true
overview: 'STRIDE is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include E-Commerce, Sneakers, Fashion, Retail, and Online Store.


  STRIDE''s developer surface includes documentation and 5 more developer resources.'
random_paper: 33
score:
  band: minimal
  composite: 5.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 7.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.83
  coverage:
    artifact_dirs: 7
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 60.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 5.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: STRIDE Domain Security
  slug: sneaker-hub-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: sneaker-hub-com
tags:
- E-Commerce
- Sneakers
- Fashion
- Retail
- Online Store
website: https://sneaker-hub.com/
---
