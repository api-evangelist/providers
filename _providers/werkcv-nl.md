---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 3.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for WerkCV services as described in the documentation.
  name: WerkCV API
  slug: werkcv-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/werkcv-nl/plans/werkcv-nl-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/werkcv-nl-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/werkcv-nl/llms/werkcv-nl-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/werkcv-nl-llms.txt
- group: agent
  href: https://artifacts.apis.io/werkcv-nl/well-known/werkcv-nl-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/werkcv-nl-well-known.yml
- group: other
  href: https://artifacts.apis.io/werkcv-nl/hosts/werkcv-nl-hosts.yml
  title: ''
  type: Hosts
  url: hosts/werkcv-nl-hosts.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://werkcv.nl/en/pricing
- group: docs
  title: ''
  type: Documentation
  url: https://werkcv.nl/en/guides
- group: auth
  href: https://artifacts.apis.io/werkcv-nl/security/werkcv-nl-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/werkcv-nl-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://werkcv.nl/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://werkcv.nl/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://werkcv.nl/voorwaarden
coverage:
  checked: '2026-11-28'
  detail: Documentation pages are rendered via JavaScript, preventing machine‑readable spec discovery.
  evidence:
  - status: 200
    url: https://werkcv.nl/en/guides
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-28'
description: WerkCV is a Dutch online CV builder that allows job seekers in the Netherlands to create ATS‑friendly resumes. Users can start for free, choose from a variety of templates, edit their content in a live editor, and pay a one‑time fee of €7.95 to download the final PDF. The service focuses on the Dutch market, offering Dutch‑language guidance, LinkedIn‑to‑CV conversion, and tools such as CV checks and ATS guidance. No subscription or recurring fees are required.
image: https://werkcv.nl/opengraph-image
layout: provider
modified: '2026-11-28'
name: WerkCV
nav: Providers
network: true
overview: 'WerkCV is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include CV Builder, Dutch, Job Search, Resume, and ATS-friendly.


  WerkCV''s developer surface includes pricing, documentation, and 8 more developer resources.'
plans:
- name: WerkCV Plans Pricing
  plan_count: 1
  slug: werkcv-nl-plans-pricing
random_paper: 1
score:
  band: emerging
  composite: 16.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 16.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.99
  coverage:
    artifact_dirs: 9
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 64.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - netherlands
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: WerkCV Domain Security
  slug: werkcv-nl-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: werkcv-nl
tags:
- CV Builder
- Dutch
- Job Search
- Resume
- ATS-friendly
website: https://werkcv.nl/
---
