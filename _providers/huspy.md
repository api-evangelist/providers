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
- group: company
  title: ''
  type: Website
  url: https://huspy.com/
- group: company
  title: ''
  type: Blog
  url: https://huspy.com/ae/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://huspy.com/ae/content/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://huspy.com/ae/content/privacy-policy
- group: auth
  href: https://artifacts.apis.io/huspy/security/huspy-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/huspy-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/huspy/terms/huspy-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/huspy-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/huspy/privacy/huspy-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/huspy-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/huspy/eligibility/huspy-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/huspy-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/huspy/data-license/huspy-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/huspy-data-license.yml
created: '2026-07-17'
description: huspy is a UAE-based proptech and digital mortgage brokerage platform headquartered in Dubai that helps home buyers search residential property, compare mortgage rates across 20+ partner banks (including ADCB, ADIB, Emirates NBD, Dubai Islamic Bank, FAB, HSBC, Mashreq and RAK Bank), get pre-approved online, and close financing in as little as two weeks versus the usual two months. It also operates a broker portal and seller listing services (professional photography, videography and portal placement). No public developer API, documentation, or /.well-known discovery surface was found during enrichment; this profile remains a company stub with a probed domain-security posture.
image: https://www.huspy.com/ae/images/home-hero-mobile.png
layout: provider
modified: '2026-07-19'
name: huspy
nav: Providers
network: true
overview: 'huspy is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Mortgage, Real Estate, PropTech, and Fintech.


  huspy''s developer surface includes engineering blog and 8 more developer resources.'
random_paper: 9
score:
  band: minimal
  composite: 10.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 11.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.25
  coverage:
    artifact_dirs: 8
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
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-arab-emirates
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - mena
    - middle-east
  previous_composite: 10.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/huspy/huspy-2026-07-25T221744.png
security:
- kind: domain-security
  name: huspy Domain Security
  slug: huspy-domain-security
  summary_line: TLSv1.3 · DMARC
slug: huspy
tags:
- Company
- Mortgage
- Real Estate
- PropTech
- Fintech
- Lending
- United Arab Emirates
- Dubai
website: https://huspy.com/
---
