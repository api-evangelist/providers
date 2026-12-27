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
- group: auth
  href: https://artifacts.apis.io/marlinequity/security/marlinequity-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/marlinequity-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://marlinequity.com
- group: company
  title: ''
  type: About
  url: https://marlinequity.com/about/
- group: other
  title: ''
  type: Portfolio
  url: https://marlinequity.com/portfolio/
- group: other
  title: ''
  type: Team
  url: https://marlinequity.com/team/
- group: company
  title: ''
  type: Blog
  url: https://marlinequity.com/news/
- group: operate
  title: ''
  type: Support
  url: https://marlinequity.com/contact/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://marlinequity.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://marlinequity.com/privacy.pdf
- group: commercial
  href: https://artifacts.apis.io/marlinequity/terms/marlinequity-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/marlinequity-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/marlinequity/privacy/marlinequity-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/marlinequity-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/marlinequity/eligibility/marlinequity-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/marlinequity-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/marlinequity/data-license/marlinequity-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/marlinequity-data-license.yml
created: '2026-07-17'
description: Marlin Equity Partners (marlinequity.com) is a global investment firm founded in 2005 and headquartered in Hermosa Beach, California, with an additional office in London. The firm acquires and builds software and technology businesses, partnering with management teams to create strategic value through operational support, organic growth, and add-on acquisitions, with particular focus on financial technology and e-commerce segments. Its portfolio has included companies such as Bazaarvoice, Medius, StarCompliance, Exegy, and Learning Pool. This profile was surfaced as a portfolio-network lead and enriched by the API Evangelist pipeline; as a private equity investor rather than a technology service provider, Marlin publishes no public API, developer portal, or technical documentation.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/marlinequity.png
layout: provider
modified: '2026-07-20'
name: Marlin Equity Partners
nav: Providers
network: true
overview: 'Marlin Equity Partners is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Private Equity, Investment, Technology, and Software.


  Marlin Equity Partners'' developer surface includes engineering blog, support, and 11 more developer resources.'
random_paper: 36
score:
  band: emerging
  composite: 11.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 12.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.52
  coverage:
    artifact_dirs: 10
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
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 11.5
  provenance: null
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
screenshot: https://apis.io/screenshots/marlinequity/marlinequity-2026-07-25T230248.png
security:
- kind: domain-security
  name: Marlin Equity Partners Domain Security
  slug: marlinequity-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: marlinequity
tags:
- Company
- Private Equity
- Investment
- Technology
- Software
- Financial Technology
- Mergers and Acquisitions
website: https://marlinequity.com
---
