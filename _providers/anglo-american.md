---
access_model:
  confidence: low
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: other
  href: https://artifacts.apis.io/anglo-american/hosts/anglo-american-hosts.yml
  title: ''
  type: Hosts
  url: hosts/anglo-american-hosts.yml
- group: other
  href: https://artifacts.apis.io/anglo-american/vendors/anglo-american-vendors.yml
  title: ''
  type: Vendors
  url: vendors/anglo-american-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.angloamerican.com/site-services/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.angloamerican.com/site-services/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.angloamerican.com/media
- group: auth
  href: https://artifacts.apis.io/anglo-american/security/anglo-american-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/anglo-american-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.angloamerican.com/
- group: commercial
  href: https://artifacts.apis.io/anglo-american/terms/anglo-american-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/anglo-american-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/anglo-american/privacy/anglo-american-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/anglo-american-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/anglo-american/eligibility/anglo-american-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/anglo-american-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/anglo-american/data-license/anglo-american-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/anglo-american-data-license.yml
coverage:
  checked: '2026-11-01'
  detail: Anglo American is a mining corporation with no public developer program or API documentation.
  evidence:
  - status: 200
    url: https://www.angloamerican.com/
  reason: not-a-software-company
  state: none
created: '2026-11-01'
description: Anglo American is a leading global mining company dedicated to responsibly producing copper, premium iron ore, and crop nutrients. The company focuses on sustainable mining practices, innovation, and technology integration across its operations worldwide, aiming to improve people's lives and support a low‑carbon future.
image: https://www.angloamerican.com/~/media/Images/A/Anglo-American-Group-v9/PLC/social-media-image/angloamerican-sm-21.jpg
layout: provider
modified: '2026-11-01'
name: Anglo American
nav: Providers
network: true
overview: Anglo American is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Mining, Metals, Sustainability, Global, and Resources.
plans:
- name: Anglo American Plans Pricing
  plan_count: 0
  slug: anglo-american-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 0
  name: Anglo American Rate Limits
  slug: anglo-american-rate-limits
score:
  band: minimal
  composite: 10.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.48
      facet: regulatory
      mean: 15.1
      score: 11.9
      weight: 0.15
    base: 10.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.48
  coverage:
    artifact_dirs: 24
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 50.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - global
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.5
  provenance:
    conformance: unknown
    mcp: derived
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
screenshot: https://apis.io/screenshots/anglo-american/anglo-american-2026-12-08T192246.png
security:
- kind: authentication
  name: Anglo American Authentication
  slug: anglo-american-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Anglo American Domain Security
  slug: anglo-american-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: anglo-american
tags:
- Mining
- Metals
- Sustainability
- Global
- Resources
website: https://www.angloamerican.com/
---
