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
  href: https://artifacts.apis.io/scentre-group/hosts/scentre-group-hosts.yml
  title: ''
  type: Hosts
  url: hosts/scentre-group-hosts.yml
- group: other
  href: https://artifacts.apis.io/scentre-group/vendors/scentre-group-vendors.yml
  title: ''
  type: Vendors
  url: vendors/scentre-group-vendors.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://www.scentregroup.com/news-and-media/latest-news/plans-to-re-open-westfield-bondi-to-the-community
- group: auth
  href: https://artifacts.apis.io/scentre-group/security/scentre-group-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/scentre-group-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.scentregroup.com/
- group: company
  title: ''
  type: Newsroom
  url: https://www.scentregroup.com/news-and-media
- group: operate
  title: ''
  type: Support
  url: https://www.scentregroup.com/contact-us
- group: start
  title: ''
  type: Portal
  url: https://partner.scentregroup.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.scentregroup.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.westfield.com.au/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/scentregroup
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/scentre-group/
- group: commercial
  href: https://artifacts.apis.io/scentre-group/terms/scentre-group-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/scentre-group-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/scentre-group/privacy/scentre-group-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/scentre-group-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/scentre-group/data-license/scentre-group-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/scentre-group-data-license.yml
created: '2026-10-22'
description: Scentre Group owns and operates 42 Westfield destinations in Australia and New Zealand, with the stated purpose of "creating extraordinary places and experiences that connect, enrich and are essential to our communities". The group was established in 2014 and offers business solutions for brands and retailers reaching Westfield customers, including the Westfield Marketing Hub at partner.scentregroup.com. It also publishes investor, sustainability and newsroom information. Surfaced via the API Evangelist harvest backlog (source australia-apidays-2026). No public API, developer portal or API documentation was found on its sites.
image: https://avatars.githubusercontent.com/scentregroup
layout: provider
modified: '2026-10-22'
name: Scentre Group
nav: Providers
network: true
overview: 'Scentre Group is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Retail, Shopping Centres, Real Estate, and Westfield.


  Scentre Group''s developer surface includes pricing, support, developer portal, and 12 more developer resources.'
random_paper: 38
score:
  band: emerging
  composite: 15.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 15.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.0
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 50.0
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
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
  previous_composite: 15.0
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
screenshot: https://apis.io/screenshots/scentre-group/scentre-group-2026-11-03T142806.png
security:
- kind: domain-security
  name: Scentre Group Domain Security
  slug: scentre-group-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: scentre-group
tags:
- Company
- Retail
- Shopping Centres
- Real Estate
- Westfield
- Australia
- New Zealand
website: https://www.scentregroup.com/
---
