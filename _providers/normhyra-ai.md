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
- group: agent
  href: https://artifacts.apis.io/normhyra-ai/llms/normhyra-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/normhyra-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/normhyra-ai/well-known/normhyra-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/normhyra-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/normhyra-ai/hosts/normhyra-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/normhyra-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/normhyra-ai/vendors/normhyra-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/normhyra-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/normhyra-ai/security/normhyra-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/normhyra-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://normhyra.ai/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://normhyra.ai/integritetspolicy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://normhyra.ai/villkor
- group: operate
  title: ''
  type: Contact
  url: https://normhyra.ai/kontakt
- group: docs
  title: ''
  type: Documentation
  url: https://normhyra.ai/llms-full.txt
coverage:
  checked: '2026-11-19'
  detail: No public API documentation or machine‑readable contract was found on the provider’s hosts.
  evidence:
  - status: 0
    url: https://api.normhyra.ai/openapi.json
  reason: no-developer-program
  state: none
created: '2026-11-19'
description: Normhyra.ai is a Swedish web tool that uses AI to calculate and compare rental prices based on the standardized normhyra system. It converts actual rent to normalized rent and vice‑versa, supports bulk upload of rent rolls, and offers integrations with AI assistants like Claude and Cursor. The service is free, requires no login, and is provided by Nordic Rent Intelligence Group AB.
image: https://normhyra.ai/images/og-image.png
layout: provider
modified: '2026-11-19'
name: Normhyra.ai
nav: Providers
network: true
overview: 'Normhyra.ai is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Swedish, Real Estate, Rental Pricing, Artificial Intelligence, and Open Source.


  Normhyra.ai''s developer surface includes documentation and 9 more developer resources.'
random_paper: 7
score:
  band: minimal
  composite: 9.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 10.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.89
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - sweden
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Normhyra.ai Domain Security
  slug: normhyra-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: normhyra-ai
tags:
- Swedish
- Real Estate
- Rental Pricing
- Artificial Intelligence
- Open Source
website: https://normhyra.ai/
---
