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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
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
  score: 10.6
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/apa-group/well-known/apa-group-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/apa-group-well-known.yml
- group: other
  href: https://artifacts.apis.io/apa-group/hosts/apa-group-hosts.yml
  title: ''
  type: Hosts
  url: hosts/apa-group-hosts.yml
- group: start
  title: ''
  type: SignUp
  url: https://www.apa.com.au/suppliers-and-contractors/register-your-interest
- group: auth
  href: https://artifacts.apis.io/apa-group/security/apa-group-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/apa-group-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://apa.com.au/
- group: company
  title: ''
  type: About
  url: https://www.apa.com.au/about-us/
- group: operate
  title: ''
  type: Contact
  url: https://www.apa.com.au/contact-us/
- group: company
  title: ''
  type: Newsroom
  url: https://www.apa.com.au/news
- group: company
  title: ''
  type: InvestorRelations
  url: https://www.apa.com.au/investors-centre/financial-results/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.apa.com.au/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.apa.com.au/privacy-statement/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/apa-group/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@insideAPA
- group: commercial
  href: https://artifacts.apis.io/apa-group/terms/apa-group-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/apa-group-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/apa-group/privacy/apa-group-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/apa-group-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/apa-group/eligibility/apa-group-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/apa-group-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/apa-group/data-license/apa-group-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/apa-group-data-license.yml
created: '2026-10-21'
description: APA Group is an Australian Securities Exchange (ASX) listed energy infrastructure business that owns and operates a portfolio of more than $20 billion in assets. It delivers around half of Australia's domestic gas through a 15,000-kilometre network of gas pipelines, alongside gas transmission, processing, compression and storage assets, and generates electricity from gas-powered and renewable assets while owning and operating battery storage and electricity transmission infrastructure. APA does not publish a public developer portal or API documentation on apa.com.au; it was surfaced via the australia-apidays-2026 harvest.
image: https://admin.apa.com.au/media/u1scurta/websiteteaserimage.jpg?width=1200&height=630&mode=crop&quality=80&format=jpg
layout: provider
modified: '2026-10-21'
name: APA Group
nav: Providers
network: true
overview: 'APA Group is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Energy, Energy Infrastructure, Gas Pipelines, and Electricity Transmission.


  APA Group''s developer surface includes signup flow, YouTube channel, and 15 more developer resources.'
random_paper: 28
score:
  band: minimal
  composite: 11.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.09
      facet: regulatory
      mean: 13.2
      score: 13.8
      weight: 0.15
    base: 10.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.05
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
    developer_ergonomics: 0.0
    discoverability: 50.0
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
  previous_composite: 11.1
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 13.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/apa-group/apa-group-2026-11-03T120916.png
security:
- kind: domain-security
  name: APA Group Domain Security
  slug: apa-group-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: apa-group
tags:
- Company
- Energy
- Energy Infrastructure
- Gas Pipelines
- Electricity Transmission
- Renewable Energy
- Australia
- ASX Listed
website: https://apa.com.au/
---
