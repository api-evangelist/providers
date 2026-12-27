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
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/solcoa/hosts/solcoa-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/solcoa-hosts.yml
- group: other
  href: https://artifacts.apis.io/solcoa/vendors/solcoa-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/solcoa-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://solcoa.com/
- group: auth
  href: https://artifacts.apis.io/solcoa/security/solcoa-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/solcoa-domain-security.yml
- group: company
  title: ''
  type: Newsroom
  url: https://solcoa.com/progress
- group: company
  title: ''
  type: Careers
  url: https://solcoa.com/careers
coverage:
  checked: '2026-12-23'
  detail: Solcoa Industries makes rare earth metals in Alameda; solcoa.com serves only a homepage, careers, progress and film page, and /developers, /docs, /api and /llms.txt all return 404.
  evidence:
  - status: 200
    url: https://solcoa.com/
  - status: 404
    url: https://solcoa.com/developers
  - status: 404
    url: https://solcoa.com/docs
  - status: 404
    url: https://solcoa.com/api
  - status: 404
    url: https://solcoa.com/llms.txt
  reason: not-a-software-company
  state: none
created: '2026-12-23'
description: Solcoa Industries is an Alameda, California manufacturer of rare earth metals. Its halide-free process and chemistry produces neodymium-praseodymium metal and co-reduced samarium-cobalt alloy on reactors it designs and builds at Solcoa Alameda, with a first commercial plant, Solcoa One, planned from mid-2027. It is backed by Bain Capital Ventures. Solcoa is a materials company and publishes no public API, developer program or machine-readable contract.
image: https://solcoa.com/og-image.png?v=ingot-1
layout: provider
modified: '2026-12-23'
name: Solcoa Industries
nav: Providers
network: true
overview: Solcoa Industries is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Rare Earth Metals, Metallurgy, Manufacturing, and Critical Minerals.
random_paper: 1
score:
  band: minimal
  composite: 2.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 5.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.9
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 50.0
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Solcoa Industries Domain Security
  slug: solcoa-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: solcoa
tags:
- Company
- Rare Earth Metals
- Metallurgy
- Manufacturing
- Critical Minerals
- Materials
website: https://solcoa.com/
---
