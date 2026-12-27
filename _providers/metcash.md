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
- group: agent
  href: https://artifacts.apis.io/metcash/well-known/metcash-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/metcash-well-known.yml
- group: other
  href: https://artifacts.apis.io/metcash/hosts/metcash-hosts.yml
  title: ''
  type: Hosts
  url: hosts/metcash-hosts.yml
- group: build
  href: https://artifacts.apis.io/metcash/integrations/metcash-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/metcash-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/metcash/vendors/metcash-vendors.yml
  title: ''
  type: Vendors
  url: vendors/metcash-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Metcash
- group: auth
  href: https://artifacts.apis.io/metcash/security/metcash-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/metcash-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.metcash.com/
- group: operate
  title: ''
  type: Support
  url: https://www.metcash.com/contact/
- group: company
  title: ''
  type: Blog
  url: https://www.metcash.com/about-us/latest-news/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.metcash.com/legal/terms-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.metcash.com/legal/privacy-policy/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/metcash/
- group: commercial
  href: https://artifacts.apis.io/metcash/terms/metcash-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/metcash-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/metcash/privacy/metcash-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/metcash-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/metcash/eligibility/metcash-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/metcash-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/metcash/data-license/metcash-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/metcash-data-license.yml
created: '2026-10-21'
description: Metcash Limited is Australia's leading wholesale distribution and marketing company, with a diversified business across food, grocery, hardware and liquor. It supplies and supports independent retailers under banners including IGA, Foodland, Campbells, Superior Food, Mitre 10, Home Hardware, Total Tools, Hardings Hardware, Cellarbrations, IGA Liquor and the Bottle-O, and operates the MetConnect retailer portal. Metcash is listed on the ASX. It was surfaced via the API Evangelist harvest backlog (australia-apidays-2026); no public developer API or documentation was identified on metcash.com.
image: https://www.metcash.com/wp-content/uploads/2024/03/cropped-cropped-metcash-ltd-logo-sans-outline-192x192-1-192x192.png
layout: provider
modified: '2026-10-22'
name: Metcash
nav: Providers
network: true
overview: 'Metcash is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Wholesale, Grocery, Retail, and Hardware.


  Metcash''s developer surface includes support, engineering blog, and 14 more developer resources.'
random_paper: 21
score:
  band: emerging
  composite: 12.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 12.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.65
  coverage:
    artifact_dirs: 15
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
  previous_composite: 12.7
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/metcash/metcash-2026-11-03T135527.png
security:
- kind: domain-security
  name: Metcash Domain Security
  slug: metcash-domain-security
  summary_line: TLSv1.3 · DMARC
slug: metcash
tags:
- Company
- Wholesale
- Grocery
- Retail
- Hardware
- Liquor
- Distribution
- Australia
website: https://www.metcash.com/
---
