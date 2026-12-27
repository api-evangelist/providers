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
  href: https://artifacts.apis.io/rinse/security/rinse-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rinse-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.rinse.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.rinse.com/services-pricing/
- group: start
  title: ''
  type: SignUp
  url: https://www.rinse.com/customers/signup/
- group: start
  title: ''
  type: Login
  url: https://www.rinse.com/accounts/login/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.rinse.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.rinse.com/privacy/
- group: company
  title: ''
  type: Blog
  url: https://www.rinse.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://www.rinse.com/contact/
- group: operate
  title: ''
  type: HelpCenter
  url: https://www.rinse.com/faqs/
- group: commercial
  href: https://artifacts.apis.io/rinse/terms/rinse-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/rinse-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/rinse/privacy/rinse-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/rinse-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/rinse/eligibility/rinse-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/rinse-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/rinse/data-license/rinse-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/rinse-data-license.yml
created: '2026-07-17'
description: Rinse is a laundry and dry cleaning delivery service that picks up customers' clothes from home, professionally cleans them, and returns them on a recurring or one-off schedule. It runs a wash & fold and dry cleaning model in which uniformed valets handle evening pickup and delivery (typically 7pm-10pm) across major U.S. metros including the San Francisco Bay Area, New York, Los Angeles, Chicago, Washington D.C., Boston, Seattle, and Austin, plus Toronto. Rinse emphasizes convenience, garment care, sustainability, and employing its valets as W-2 employees with benefits. The company is backed by Partech and is tracked in the API Evangelist network. As of this enrichment pass Rinse publishes a consumer web and mobile product but no public developer API, developer portal, or API documentation.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/rinse.png
layout: provider
modified: '2026-07-21'
name: Rinse
nav: Providers
network: true
overview: 'Rinse is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Laundry, Dry Cleaning, and Delivery.


  Rinse''s developer surface includes pricing, signup flow, engineering blog, support, and 10 more developer resources.'
random_paper: 25
score:
  band: emerging
  composite: 15.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 16.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.73
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 15.7
  provenance: null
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
screenshot: https://apis.io/screenshots/rinse/rinse-2026-09-02T153836.png
security:
- kind: domain-security
  name: Rinse Domain Security
  slug: rinse-domain-security
  summary_line: TLSv1.3 · DMARC
slug: rinse
tags:
- Company
- Consumer
- Laundry
- Dry Cleaning
- Delivery
- Logistics
- On-Demand
- Local Services
website: https://www.rinse.com/
---
