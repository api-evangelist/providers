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
  href: https://artifacts.apis.io/bricklanecom/hosts/bricklanecom-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bricklanecom-hosts.yml
- group: other
  href: https://artifacts.apis.io/bricklanecom/vendors/bricklanecom-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bricklanecom-vendors.yml
- group: auth
  href: https://artifacts.apis.io/bricklanecom/security/bricklanecom-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bricklanecom-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.bricklane.com
- group: company
  title: ''
  type: About
  url: https://www.bricklane.com/about
- group: operate
  title: ''
  type: Contact
  url: https://www.bricklane.com/contact
- group: company
  title: ''
  type: Careers
  url: https://www.bricklane.com/careers
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.bricklane.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.bricklane.com/terms
- group: commercial
  href: https://artifacts.apis.io/bricklanecom/terms/bricklanecom-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bricklanecom-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bricklanecom/privacy/bricklanecom-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bricklanecom-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/bricklanecom/data-license/bricklanecom-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/bricklanecom-data-license.yml
coverage:
  checked: '2026-10-03'
  detail: No machine‑readable API specification found on the website.
  evidence:
  - status: 200
    url: https://www.bricklane.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-03'
description: Bricklane is a UK‑based proptech platform that enables professional investors to buy, improve and rent out single‑family homes responsibly. By leveraging technology and data‑driven acquisition, Bricklane offers a transparent, diversified real‑estate investment product, handling property management, tenant services and compliance. The company aims to modernise the rental market, delivering stable returns while promoting energy‑efficient, high‑quality housing for residents across the United Kingdom.
image: https://cdn.prod.website-files.com/65421c2fa7da4d07171ea32a/6571e61796bc4c0413b16457_Header%20part%201%20(1).png
layout: provider
modified: '2026-10-03'
name: Bricklanecom
nav: Providers
network: true
overview: Bricklanecom is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include PropTech, Real Estate, Investment, United Kingdom, and Rentals.
random_paper: 18
score:
  band: minimal
  composite: 9.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 10.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.54
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 9.5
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
screenshot: https://apis.io/screenshots/bricklanecom/bricklanecom-2026-11-03T122557.png
security:
- kind: domain-security
  name: Bricklanecom Domain Security
  slug: bricklanecom-domain-security
  summary_line: TLSv1.3 · HSTS
slug: bricklanecom
tags:
- PropTech
- Real Estate
- Investment
- United Kingdom
- Rentals
website: https://www.bricklane.com
---
