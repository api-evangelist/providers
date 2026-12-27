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
  href: https://artifacts.apis.io/aurizon/hosts/aurizon-hosts.yml
  title: ''
  type: Hosts
  url: hosts/aurizon-hosts.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Aurizon
- group: auth
  href: https://artifacts.apis.io/aurizon/security/aurizon-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aurizon-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://aurizon.com.au/
- group: company
  title: ''
  type: Newsroom
  url: https://aurizon.com.au/news
- group: operate
  title: ''
  type: Support
  url: https://aurizon.com.au/contact
- group: start
  title: ''
  type: Login
  url: https://aurizon.com.au/portals/customers
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aurizon.com.au/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://aurizon.com.au/terms-and-conditions-for-customer-portal
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/aurizon
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/user/aurizonchannel
- group: commercial
  href: https://artifacts.apis.io/aurizon/terms/aurizon-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/aurizon-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/aurizon/privacy/aurizon-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/aurizon-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/aurizon/eligibility/aurizon-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/aurizon-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/aurizon/data-license/aurizon-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/aurizon-data-license.yml
created: '2026-10-21'
description: 'Aurizon (Aurizon Holdings Limited, ASX: AZJ, formerly QR National) describes itself as Australia''s largest rail freight operator. Its own site says it moves more than 250 million tonnes of Australian commodities each year to domestic and international markets, across coal, bulk and containerised freight, and it also runs a rail network business. Customers and suppliers use web portals such as FreightOnline and Customer Online. Aurizon does not publish a public developer portal or API documentation.'
image: https://media.aurizon.com.au/-/media/foundation/aurizon/favicons/favicon-192x192471bfae4.png?rev=b2f9d1814c284c868890c3b45b359948&hash=67F851EB80A6A4CF0D15ACFA7D817D89
layout: provider
modified: '2026-10-21'
name: Aurizon
nav: Providers
network: true
overview: 'Aurizon is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Rail Freight, Logistics, Transportation, and Mining.


  Aurizon''s developer surface includes support, YouTube channel, and 13 more developer resources.'
random_paper: 16
score:
  band: emerging
  composite: 14.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 14.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.98
  coverage:
    artifact_dirs: 14
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 50.0
    operational_transparency: 4.8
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
  previous_composite: 14.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/aurizon/aurizon-2026-11-03T121335.png
security:
- kind: domain-security
  name: Aurizon Domain Security
  slug: aurizon-domain-security
  summary_line: TLSv1.2 · DMARC
slug: aurizon
tags:
- Company
- Rail Freight
- Logistics
- Transportation
- Mining
- Australia
- Supply Chain
website: https://aurizon.com.au/
---
