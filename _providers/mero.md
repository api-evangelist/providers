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
  type: Blog
  url: https://www.mero.co/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://www.mero.co/blog/rss.xml
- group: company
  title: ''
  type: Website
  url: https://mero.co
- group: commercial
  title: ''
  type: Pricing
  url: https://mero.co/pricing
- group: company
  title: ''
  type: Blog
  url: https://mero.co/blog
- group: operate
  title: ''
  type: Support
  url: https://support.mero.co/en/
- group: start
  title: ''
  type: Login
  url: https://app.mero.co
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mero.co/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mero.co/privacy-policy
- group: auth
  href: https://artifacts.apis.io/mero/security/mero-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mero-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/mero/terms/mero-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/mero-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/mero/privacy/mero-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/mero-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/mero/eligibility/mero-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/mero-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/mero/ai-preferences/mero-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/mero-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/mero/data-license/mero-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/mero-data-license.yml
created: '2026-07-17'
description: 'Mero is a Canadian SaaS platform for commercial building cleaning operations that uses smart sensors and analytics to automatically log, validate, and prove cleaning activity without manual input from janitorial staff. Its product is organized into three modules: Validate (hands-free proof that cleaning was completed), Dispatch (occupancy- and supply-driven scheduling), and Inspect (in-app QA and inspection tooling). Mero serves janitorial companies, property managers, and commercial facilities, with data captured across roughly 100M square feet at customers including Harvard, Colliers, and Toronto Pearson Airport. The company advertises a data-integration API and a Zapier connector to send and receive data with other tools, but publishes no public developer portal, API reference, or machine-readable specification; API access is gated behind a sales demo.'
image: https://cdn.prod.website-files.com/6111627014d0c2d40cdc27e0/63be536e464ebd43eebd0c02_logo-mero%20(1).svg
layout: provider
modified: '2026-10-06'
name: Mero
nav: Providers
network: true
overview: 'Mero is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cleaning, Facilities Management, Janitorial, and Building Operations.


  Mero''s developer surface includes engineering blog, pricing, support, and 12 more developer resources.'
random_paper: 35
score:
  band: emerging
  composite: 15.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 16.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.62
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 15.6
  provenance: null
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
screenshot: https://apis.io/screenshots/mero/mero-2026-08-07T172610.png
security:
- kind: domain-security
  name: Mero Domain Security
  slug: mero-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: mero
tags:
- Company
- Cleaning
- Facilities Management
- Janitorial
- Building Operations
- IoT
- Sensors
- Software-as-a-Service
- Occupancy
website: https://mero.co
---
