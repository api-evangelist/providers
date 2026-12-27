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
  href: https://artifacts.apis.io/club-feast/security/club-feast-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/club-feast-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.clubfeast.com
- group: company
  title: ''
  type: Blog
  url: https://app.clubfeast.com/blog
- group: operate
  title: ''
  type: Support
  url: https://app.clubfeast.com/contact-us
- group: start
  title: ''
  type: Login
  url: https://order.clubfeast.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://app.clubfeast.com/legal/terms_of_service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://app.clubfeast.com/legal/privacy_policy
- group: commercial
  href: https://artifacts.apis.io/club-feast/terms/club-feast-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/club-feast-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/club-feast/privacy/club-feast-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/club-feast-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/club-feast/eligibility/club-feast-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/club-feast-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/club-feast/ai-preferences/club-feast-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/club-feast-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/club-feast/data-license/club-feast-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/club-feast-data-license.yml
created: '2026-07-17'
description: Club Feast is a technology-enabled restaurant delivery and corporate catering company founded in 2020 by Atallah Atallah, Ghazi Atallah, and Chris Miao. It began as a subscription-based consumer meal service delivering signature dishes from neighborhood restaurants at deep discounts through a pre-order, scheduled batch-delivery model, and has since focused on corporate catering, group meal ordering with individual customization, event catering, and managed office pantry services for teams. Club Feast handles restaurant partnerships, menu curation, driver logistics, and delivery while employees select meals through its web app. The company raised seed funding led by General Catalyst and operates primarily in the San Francisco Bay Area. Club Feast does not currently publish a public developer API, portal, or specification; this profile tracks its company identity and public web surface within the API Evangelist network.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/club-feast.png
layout: provider
modified: '2026-07-18'
name: Club Feast
nav: Providers
network: true
overview: 'Club Feast is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Food Delivery, Corporate Catering, Restaurant, and Logistics.


  Club Feast''s developer surface includes engineering blog, support, and 10 more developer resources.'
random_paper: 38
score:
  band: emerging
  composite: 13.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 14.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.92
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 13.9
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
screenshot: https://apis.io/screenshots/club-feast/club-feast-2026-07-25T205728.png
security:
- kind: domain-security
  name: Club Feast Domain Security
  slug: club-feast-domain-security
  summary_line: TLSv1.3 · DMARC
slug: club-feast
tags:
- Company
- Food Delivery
- Corporate Catering
- Restaurant
- Logistics
- Meal Subscription
- Office Pantry
website: https://www.clubfeast.com
---
