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
  type: BlogRSS
  url: https://blog.ollie.com/feed/
- group: auth
  href: https://artifacts.apis.io/ollie/security/ollie-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ollie-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.ollie.com/
- group: company
  title: ''
  type: Blog
  url: https://blog.ollie.com/
- group: start
  title: ''
  type: SignUp
  url: https://www.ollie.com/onboarding/
- group: operate
  title: ''
  type: Support
  url: https://www.ollie.com/faqs/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ollie.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ollie.com/privacy-policy/
- group: commercial
  href: https://artifacts.apis.io/ollie/terms/ollie-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ollie-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ollie/privacy/ollie-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ollie-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/ollie/eligibility/ollie-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ollie-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/ollie/ai-preferences/ollie-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/ollie-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/ollie/data-license/ollie-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/ollie-data-license.yml
created: '2026-07-17'
description: Ollie (ollie.com, formerly myollie.com) is a direct-to-consumer pet health company that makes fresh, human-grade dog food tailored to each dog. Customers build a personalized meal plan from their dog's profile (breed, age, weight, activity, allergies), and Ollie delivers pre-portioned, chef-and-vet-developed recipes on a recurring subscription, along with app-based health tracking and check-ins. The company reports having served more than one million dogs. Ollie is a venture-backed consumer brand and a portfolio company of Canaan Partners; it operates as a subscription e-commerce and mobile-app business and does not publish a public developer platform, API, or developer documentation.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ollie.png
layout: provider
modified: '2026-10-06'
name: Ollie
nav: Providers
network: true
overview: 'Ollie is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Pets, Pet Food, Dog Food, and Direct to Consumer.


  Ollie''s developer surface includes engineering blog, signup flow, support, and 10 more developer resources.'
random_paper: 13
score:
  band: emerging
  composite: 14.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 12.1
      score: 7.8
      weight: 0.15
    base: 14.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.1
  coverage:
    artifact_dirs: 11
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
  previous_composite: 14.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ollie/ollie-2026-08-07T190123.png
security:
- kind: domain-security
  name: Ollie Domain Security
  slug: ollie-domain-security
  summary_line: TLSv1.3 · DMARC
slug: ollie
tags:
- Company
- Pets
- Pet Food
- Dog Food
- Direct to Consumer
- Subscription
- E-Commerce
- Consumer Health
website: https://www.ollie.com/
---
