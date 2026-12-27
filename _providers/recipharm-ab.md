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
  href: https://artifacts.apis.io/recipharm-ab/hosts/recipharm-ab-hosts.yml
  title: ''
  type: Hosts
  url: hosts/recipharm-ab-hosts.yml
- group: other
  href: https://artifacts.apis.io/recipharm-ab/vendors/recipharm-ab-vendors.yml
  title: ''
  type: Vendors
  url: vendors/recipharm-ab-vendors.yml
- group: auth
  href: https://artifacts.apis.io/recipharm-ab/security/recipharm-ab-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/recipharm-ab-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://recipharm.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.recipharm.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.recipharm.com/terms-conditions
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 403
    url: https://recipharm.com/mcp
  - status: 403
    url: https://www.recipharm.com/mcp
  - status: 200
    url: https://recipharm.com
  reason: no-developer-program
  state: none
created: '2026-12-14'
description: Recipharm AB is a Swedish contract development and manufacturing organization (CDMO) that provides end‑to‑end pharmaceutical development and manufacturing services. The company supports clients from early drug discovery through commercial production, offering expertise in formulation, sterile fill‑finish, analytical testing, and regulatory compliance. Recipharm operates globally with facilities in Europe and the United States, focusing on innovative therapies and high‑potency products. The website provides detailed information about its services, sustainability initiatives, and corporate governance, reflecting its commitment to quality and patient safety.
image: https://www.recipharm.com/sites/recipharm-corp/files/recipharm/recipharm-og-logo.jpg
layout: provider
modified: '2026-12-14'
name: Recipharm Ab
nav: Providers
network: true
overview: Recipharm Ab is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, CDMO, Pharmaceuticals, Contract Development, and Manufacturing.
random_paper: 35
score:
  band: minimal
  composite: 7.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.53
      facet: regulatory
      mean: 15.1
      score: 11.6
      weight: 0.15
    base: 8.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.7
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
    developer_ergonomics: 0.0
    discoverability: 48.2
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
  previous_composite: 7.7
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Recipharm Ab Domain Security
  slug: recipharm-ab-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
slug: recipharm-ab
tags:
- Company
- CDMO
- Pharmaceuticals
- Contract Development
- Manufacturing
website: https://recipharm.com
---
