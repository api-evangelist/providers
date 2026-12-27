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
  href: https://artifacts.apis.io/nexamp/security/nexamp-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nexamp-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/nexamp/llms/nexamp-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/nexamp-llms.txt
- group: other
  href: https://artifacts.apis.io/nexamp/review.yml
  title: ''
  type: Review
  url: review.yml
- group: company
  title: ''
  type: Website
  url: https://www.nexamp.com/
- group: start
  title: ''
  type: Portal
  url: https://community.nexamp.com/
- group: start
  title: ''
  type: Login
  url: https://community.nexamp.com/
- group: operate
  title: ''
  type: Support
  url: https://www.nexamp.com/contact-us
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.nexamp.com/hc/en-us
- group: company
  title: ''
  type: Blog
  url: https://www.nexamp.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.nexamp.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.nexamp.com/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Nexamp
- group: company
  title: ''
  type: About
  url: https://www.nexamp.com/about-us
- group: company
  title: ''
  type: Careers
  url: https://www.nexamp.com/careers
- group: company
  title: ''
  type: Press
  url: https://www.nexamp.com/media
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/nexamp_stock/
- group: commercial
  href: https://artifacts.apis.io/nexamp/terms/nexamp-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/nexamp-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/nexamp/privacy/nexamp-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/nexamp-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/nexamp/eligibility/nexamp-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/nexamp-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/nexamp/ai-preferences/nexamp-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/nexamp-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/nexamp/data-license/nexamp-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/nexamp-data-license.yml
created: '2026-08-01'
description: 'Nexamp is a Boston-based clean energy company, founded in 2007 by two U.S. Army veterans, that develops, builds, owns and operates distributed solar generation and battery storage across the United States and is one of the country''s largest fully integrated community solar providers. The company runs end-to-end: project development and acquisition, engineering and design, construction, asset operations, and subscriber management for residential and commercial community solar customers, alongside power purchase agreements, land leasing for solar farm hosts, energy storage, and standalone development and asset-management services. Customer-facing software is delivered through the community.nexamp.com subscriber portal and the portal.nexamp.com Decarbonization Platform. As of the 2026-08-01 enrichment pass Nexamp publishes no public developer program, API documentation, SDKs, or machine-readable API contract; the api.nexamp.com host that exists is gated behind Microsoft Entra
  ID and is not publicly documented.'
image: https://cdn.sanity.io/images/t3nokka8/production/e0f411457e5f4d4f963fda40c08a8c148d36f22e-508x102.svg
layout: provider
modified: '2026-08-01'
name: Nexamp
nav: Providers
network: true
overview: 'Nexamp is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Energy, Solar, Clean Energy, and Community Solar.


  Nexamp''s developer surface includes developer portal, support, engineering blog, and 18 more developer resources.'
random_paper: 9
score:
  band: emerging
  composite: 15.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.61
      facet: regulatory
      mean: 13.2
      score: 9.1
      weight: 0.15
    base: 15.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.36
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 57.1
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 15.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 9.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/nexamp/nexamp-2026-08-07T185144.png
security:
- kind: domain-security
  name: Nexamp Domain Security
  slug: nexamp-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: nexamp
tags:
- Company
- Energy
- Solar
- Clean Energy
- Community Solar
- Renewable Energy
- Energy Storage
- Sustainability
- Utilities
website: https://www.nexamp.com/
---
