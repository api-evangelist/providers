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
  href: https://artifacts.apis.io/sandfire-resources/hosts/sandfire-resources-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sandfire-resources-hosts.yml
- group: auth
  href: https://artifacts.apis.io/sandfire-resources/security/sandfire-resources-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sandfire-resources-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.sandfire.com.au/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.sandfire.com.au/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sandfire.com.au/wp-content/uploads/2024/08/Privacy-Policy_2024-1.pdf
- group: company
  title: ''
  type: Newsroom
  url: https://www.sandfire.com.au/news/
- group: other
  title: ''
  type: Leadership
  url: https://www.sandfire.com.au/about-sandfire/leadership/
- group: operate
  title: ''
  type: Support
  url: https://www.sandfire.com.au/contact-us/
- group: company
  title: ''
  type: Investors
  url: https://www.sandfire.com.au/investors/
- group: company
  title: ''
  type: Careers
  url: https://www.sandfire.com.au/careers/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/sandfire-resources/
- group: commercial
  href: https://artifacts.apis.io/sandfire-resources/terms/sandfire-resources-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/sandfire-resources-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/sandfire-resources/privacy/sandfire-resources-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/sandfire-resources-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/sandfire-resources/data-license/sandfire-resources-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/sandfire-resources-data-license.yml
created: '2026-10-22'
description: Sandfire Resources (Sandfire) is a global copper producer that describes its mission as mining copper sustainably to energise the future. Its website lists operations and projects including MATSA (Spain), Motheo (Botswana), Kalkaroo and DeGrussa (Australia) and Black Butte (United States), plus exploration, and it publishes ASX announcements, financial, quarterly and sustainability reports for investors. Sandfire is headquartered on Whadjuk Noongar land in Western Australia. No public developer API, documentation or developer portal was found on its site; this profile records its corporate web presence.
image: https://www.sandfire.com.au/wp-content/uploads/2022/02/Sandfire-Logo-Version1_CMYK.svg
layout: provider
modified: '2026-10-22'
name: Sandfire Resources
nav: Providers
network: true
overview: 'Sandfire Resources is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Mining, Copper, Natural Resources, and Sustainability.


  Sandfire Resources'' developer surface includes support and 13 more developer resources.'
random_paper: 36
score:
  band: minimal
  composite: 10.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 11.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.67
  coverage:
    artifact_dirs: 13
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
  previous_composite: 10.7
  provenance:
    mcp: derived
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
screenshot: https://apis.io/screenshots/sandfire-resources/sandfire-resources-2026-11-03T142706.png
security:
- kind: domain-security
  name: Sandfire Resources Domain Security
  slug: sandfire-resources-domain-security
  summary_line: TLSv1.3 · DMARC
slug: sandfire-resources
tags:
- Company
- Mining
- Copper
- Natural Resources
- Sustainability
- Australia
- ASX Listed
website: https://www.sandfire.com.au/
---
