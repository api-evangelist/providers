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
    consent_identity: signal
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 4.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Tier1 Technical provides managed IT services; the API documentation is not publicly machine‑readable, only markdown guides are available.
  name: Tier1 API
  slug: tier1-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/tier1-nz/llms/tier1-nz-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tier1-nz-llms.txt
- group: agent
  href: https://artifacts.apis.io/tier1-nz/well-known/tier1-nz-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tier1-nz-well-known.yml
- group: other
  href: https://artifacts.apis.io/tier1-nz/hosts/tier1-nz-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tier1-nz-hosts.yml
- group: other
  href: https://artifacts.apis.io/tier1-nz/vendors/tier1-nz-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tier1-nz-vendors.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://tier1.nz/plans-service-levels
- group: auth
  href: https://artifacts.apis.io/tier1-nz/security/tier1-nz-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tier1-nz-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tier1.nz/
- group: docs
  title: ''
  type: Documentation
  url: https://tier1.nz/why-tier1/process-documentation/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tier1.nz/terms-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tier1.nz/privacy-policy/
coverage:
  checked: '2026-11-26'
  detail: Documentation pages are markdown but no machine‑readable OpenAPI spec is available.
  evidence:
  - status: 200
    url: https://tier1.nz/resources/guides/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-26'
description: Tier1 Technical Ltd is a New Zealand managed IT provider founded in 2020, offering managed IT support, cyber security, Microsoft 365, and IT projects for NZ businesses. With regional offices in Auckland, Taupō and Gisborne, they serve a range of industries, providing proactive monitoring, security‑first solutions, and reliable service to help businesses focus on their core work.
image: https://tier1.nz/tier1-social.webp
layout: provider
modified: '2026-11-26'
name: Tier1 Technical Ltd
nav: Providers
network: true
overview: 'Tier1 Technical Ltd is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Managed IT, Cybersecurity, Microsoft 365, New Zealand, and IT Services.


  Tier1 Technical Ltd''s developer surface includes pricing, documentation, and 8 more developer resources.'
random_paper: 2
score:
  band: emerging
  composite: 14.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.48
      facet: regulatory
      mean: 15.1
      score: 11.9
      weight: 0.15
    base: 14.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.98
  coverage:
    artifact_dirs: 7
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 75.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - new-zealand
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Tier1 Technical Ltd Domain Security
  slug: tier1-nz-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: tier1-nz
tags:
- Managed IT
- Cybersecurity
- Microsoft 365
- New Zealand
- IT Services
website: https://tier1.nz/
---
