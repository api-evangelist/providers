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
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/roadsurfer/security/roadsurfer-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/roadsurfer-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://roadsurfer.com
- group: company
  title: ''
  type: Blog
  url: https://roadsurfer.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://rent-help.roadsurfer.com/hc/en-us
- group: start
  title: ''
  type: Login
  url: https://account.roadsurfer.com
- group: commercial
  title: ''
  type: Pricing
  url: https://roadsurfer.com/deals/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://roadsurfer.com/terms-and-conditions/website/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://roadsurfer.com/privacy-policy/
- group: company
  title: ''
  type: About
  url: https://roadsurfer.com/about/
- group: company
  title: ''
  type: Careers
  url: https://roadsurfer.com/jobs/
- group: agent
  href: https://artifacts.apis.io/roadsurfer/llms/roadsurfer-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/roadsurfer-llms.txt
- group: commercial
  href: https://artifacts.apis.io/roadsurfer/terms/roadsurfer-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/roadsurfer-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/roadsurfer/eligibility/roadsurfer-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/roadsurfer-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/roadsurfer/ai-preferences/roadsurfer-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/roadsurfer-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/roadsurfer/data-license/roadsurfer-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/roadsurfer-data-license.yml
created: '2026-07-17'
description: Roadsurfer is a Munich-based camper van, motorhome, and RV travel company founded in 2016, operating a fleet of 10,000+ vehicles across 100+ pick-up/drop-off locations in 16 countries in Europe and North America. Beyond flexible RV rentals it offers RV subscriptions, RV sales, one-way "Rallies," and roadsurfer Spots, a network of 10,000+ hand-picked European campsites. Roadsurfer is a consumer-facing brand with no public developer API; this profile captures its identity, web properties, and published llms.txt for the API Evangelist network. Backed by HV Capital.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/roadsurfer.png
layout: provider
modified: '2026-07-21'
name: Roadsurfer
nav: Providers
network: true
overview: 'Roadsurfer is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Travel, Mobility, and Camper Van Rental.


  Roadsurfer''s developer surface includes engineering blog, support, pricing, and 12 more developer resources.'
random_paper: 5
score:
  band: emerging
  composite: 15.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 16.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.64
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 15.6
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
screenshot: https://apis.io/screenshots/roadsurfer/roadsurfer-2026-09-02T154001.png
security:
- kind: domain-security
  name: Roadsurfer Domain Security
  slug: roadsurfer-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: roadsurfer
tags:
- Company
- Consumer
- Travel
- Mobility
- Camper Van Rental
- RV Rental
- Tourism
- Subscription
website: https://roadsurfer.com
---
