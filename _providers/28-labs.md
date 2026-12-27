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
  type: Website
  url: https://sheswell.co
- group: commercial
  title: ''
  type: Pricing
  url: https://sheswell.co/plans
- group: start
  title: ''
  type: SignUp
  url: https://sheswell.co/get-started
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sheswell.co/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sheswell.co/privacy-policy
- group: operate
  title: ''
  type: Support
  url: mailto:info@sheswell.app
- group: auth
  href: https://artifacts.apis.io/28-labs/security/28-labs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/28-labs-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/28-labs/terms/28-labs-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/28-labs-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/28-labs/privacy/28-labs-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/28-labs-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/28-labs/eligibility/28-labs-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/28-labs-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/28-labs/ai-preferences/28-labs-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/28-labs-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/28-labs/data-license/28-labs-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/28-labs-data-license.yml
created: '2026-07-17'
description: 28labs Inc. operates She's Well (sheswell.co), a consumer fertility-care platform that bundles egg freezing, fertility testing, IVF coordination, clinic visits, labs, medications, and concierge nurse support into a single transparent subscription plan starting at $249/month over up to 60 months. The company was surfaced as a portfolio company of 500 Global and added to the API Evangelist network. It is a business-to-consumer digital-health service with no public developer platform, API, SDKs, or developer documentation at this time; this profile captures its identity and domain-security posture.
image: https://sheswell.co/og.jpg
layout: provider
modified: '2026-07-17'
name: 28 labs
nav: Providers
network: true
overview: '28 labs is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fertility, Healthcare, Digital Health, and Femtech.


  28 labs'' developer surface includes pricing, signup flow, support, and 9 more developer resources.'
random_paper: 9
score:
  band: emerging
  composite: 16.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 12.1
      score: 8.7
      weight: 0.15
    base: 16.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.19
  coverage:
    artifact_dirs: 9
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
    developer_ergonomics: 4.7
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 16.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/28-labs/28-labs-2026-07-25T181129.png
security:
- kind: domain-security
  name: 28 labs Domain Security
  slug: 28-labs-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: 28-labs
tags:
- Company
- Fertility
- Healthcare
- Digital Health
- Femtech
- Subscription
- Consumer
website: https://sheswell.co
---
