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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/igo-com-au/hosts/igo-com-au-hosts.yml
  title: ''
  type: Hosts
  url: hosts/igo-com-au-hosts.yml
- group: other
  href: https://artifacts.apis.io/igo-com-au/vendors/igo-com-au-vendors.yml
  title: ''
  type: Vendors
  url: vendors/igo-com-au-vendors.yml
- group: auth
  href: https://artifacts.apis.io/igo-com-au/security/igo-com-au-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/igo-com-au-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://igo.com.au/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://igo.com.au/site/utilities/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://igo.com.au/site/utilities/privacy-and-disclaimer
- group: operate
  title: ''
  type: Support
  url: https://igo.com.au/site/caring/contact-us-1
- group: company
  title: ''
  type: News
  url: https://igo.com.au/site/investor-center/ASX-Announcements
- group: company
  title: ''
  type: Careers
  url: https://careers.igo.com.au/
- group: other
  title: ''
  type: Leadership
  url: https://igo.com.au/site/our-business/leadership
- group: commercial
  href: https://artifacts.apis.io/igo-com-au/terms/igo-com-au-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/igo-com-au-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/igo-com-au/privacy/igo-com-au-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/igo-com-au-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/igo-com-au/eligibility/igo-com-au-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/igo-com-au-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/igo-com-au/data-license/igo-com-au-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/igo-com-au-data-license.yml
created: '2026-10-21'
description: IGO Limited is an ASX 100 listed Western Australian mining company focused on discovering, developing and delivering the critical minerals needed for clean energy and electrification. It owns and operates the Nova nickel-copper-cobalt operation in the Fraser Range and holds a lithium joint venture with Tianqi Lithium Corporation comprising a 51% stake in the Greenbushes Lithium Mine and the Kwinana lithium hydroxide refinery. No public developer API, documentation or developer portal was found on igo.com.au (surfaced via the australia-apidays-2026 harvest).
image: https://igo.com.au/site/irmcustomizationfile/38/logo_crop_trans.png
layout: provider
modified: '2026-10-21'
name: IGO Limited
nav: Providers
network: true
overview: 'IGO Limited is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Mining, Critical Minerals, Lithium, and Nickel.


  IGO Limited''s developer surface includes support, product news, and 12 more developer resources.'
random_paper: 22
score:
  band: emerging
  composite: 11.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 13.2
      score: 8.1
      weight: 0.15
    base: 12.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.32
  coverage:
    artifact_dirs: 13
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
    developer_ergonomics: 4.7
    discoverability: 51.8
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.3
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 8.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/igo-com-au/igo-com-au-2026-11-03T133645.png
security:
- kind: domain-security
  name: IGO Limited Domain Security
  slug: igo-com-au-domain-security
  summary_line: TLSv1.3 · DMARC
slug: igo-com-au
tags:
- Company
- Mining
- Critical Minerals
- Lithium
- Nickel
- Clean Energy
- Australia
website: https://igo.com.au/
---
