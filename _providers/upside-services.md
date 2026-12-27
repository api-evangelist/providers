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
artifact_total: 2
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://www.upside.com/blog/rss.xml
- group: auth
  href: https://artifacts.apis.io/upside-services/security/upside-services-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/upside-services-trust-center.yml
- group: auth
  title: Compliance
  type: Compliance
  url: https://trust.upside.com/
- group: auth
  href: https://artifacts.apis.io/upside-services/security/upside-services-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/upside-services-domain-security.yml
- group: company
  title: Website
  type: Website
  url: https://www.upside.com/
- group: company
  title: About
  type: About
  url: https://www.upside.com/about
- group: company
  title: Blog
  type: Blog
  url: https://www.upside.com/blog
- group: operate
  title: Newsroom
  type: PressReleases
  url: https://www.upside.com/newsroom
- group: company
  title: Careers
  type: Careers
  url: https://www.upside.com/careers
- group: operate
  title: Support
  type: Support
  url: https://support.upside.com/hc/en-us
- group: start
  title: Login
  type: Login
  url: https://dashboard.upside.com/login
- group: commercial
  title: Terms of Service
  type: TermsOfService
  url: https://www.upside.com/data-and-security/terms
- group: commercial
  title: Privacy Policy
  type: PrivacyPolicy
  url: https://www.upside.com/data-and-security/privacy-policy
- group: company
  title: Partner Tech Integration
  type: Partners
  url: https://www.upside.com/partnerships/tech-integration
- group: agent
  href: https://artifacts.apis.io/upside-services/llms/upside-services-llms.txt
  title: LLMs.txt
  type: LLMsTxt
  url: llms/upside-services-llms.txt
- group: agent
  href: https://artifacts.apis.io/upside-services/well-known/upside-services-well-known.yml
  title: Well-Known Probe Index
  type: WellKnownProbe
  url: well-known/upside-services-well-known.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/upside-services
- group: commercial
  href: https://artifacts.apis.io/upside-services/terms/upside-services-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/upside-services-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/upside-services/privacy/upside-services-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/upside-services-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/upside-services/eligibility/upside-services-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/upside-services-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/upside-services/ai-preferences/upside-services-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/upside-services-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/upside-services/data-license/upside-services-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/upside-services-data-license.yml
created: '2026-07-17'
description: Upside (Upside Services, Inc.) is a retail technology company whose platform delivers personalized cash-back offers on gas, groceries, and dining to more than five million consumers through the Upside app and embedded partner experiences. Merchants across fuel and convenience, grocery, and restaurants pay only for measured incremental profit, verified against control groups. Upside operates an enterprise partner API used by companies like Fiserv, GasBuddy, Lyft, Uber, and Marqeta to embed offers, but publishes no public developer portal, API documentation, or SDKs - API access is arranged through its partnerships team. Backed by DCVC (first invested 2016).
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/upside-services.png
layout: provider
modified: '2026-10-06'
name: Upside Services
nav: Providers
network: true
overview: 'Upside Services is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cashback, Retail, Fuel, and Grocery.


  Upside Services'' developer surface includes engineering blog, support, and 20 more developer resources.'
random_paper: 3
score:
  band: emerging
  composite: 18.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.05
      facet: regulatory
      mean: 15.1
      score: 15.4
      weight: 0.15
    base: 18.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.84
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 55.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 57.1
    operational_transparency: 4.8
  previous_composite: 18.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/upside-services/upside-services-2026-09-02T165100.png
security:
- kind: domain-security
  name: Upside Services Domain Security
  slug: upside-services-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Upside Services Trust Center
  slug: upside-services-trust-center
  summary_line: SOC 2, ISO 27001, PCI DSS
slug: upside-services
tags:
- Company
- Cashback
- Retail
- Fuel
- Grocery
- Restaurant
- Loyalty
- Consumer Incentives
website: https://www.upside.com/
---
