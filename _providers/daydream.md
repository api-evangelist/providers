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
  url: https://www.daydream.dental
- group: company
  title: ''
  type: Blog
  url: https://www.daydream.dental/blog
- group: operate
  title: ''
  type: Support
  url: mailto:support@daydream.dental
- group: start
  title: ''
  type: SignUp
  url: https://www.daydream.dental/demo-call
- group: start
  title: ''
  type: Login
  url: https://app.daydream.dental/dashboard
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.daydream.dental/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.daydream.dental/terms-of-service
- group: auth
  title: ''
  type: TrustCenter
  url: https://hipaa.daydream.dental
- group: auth
  href: https://artifacts.apis.io/daydream/security/daydream-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/daydream-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/daydream/terms/daydream-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/daydream-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/daydream/privacy/daydream-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/daydream-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/daydream/eligibility/daydream-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/daydream-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/daydream/data-license/daydream-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/daydream-data-license.yml
created: '2026-07-17'
description: DayDream Dental is a full-service dental billing and revenue cycle management (RCM) provider that runs the insurance and billing operations for dental practices and DSOs so clinical teams can focus on patient care. Services span insurance verification with custom coding breakdowns saved directly to the practice management system (PMS), clean claims submission with attachments and narratives, payment posting with accurate insurance adjustments, diligent claim follow-up every seven days until paid with denials appealed, and patient billing via text, email, and mail. DayDream operates a HIPAA-focused trust center and a client dashboard app, and publishes a blog, CDT-code and payer references, videos, and demo scheduling for onboarding new offices. This is a service company rather than an API provider — it publishes no public developer portal, API reference, or OpenAPI.
image: https://cdn.prod.website-files.com/68362d58021f1b602d042278/683a570cb5eda385ddd2d2a9_og%20daydream.png
layout: provider
modified: '2026-07-18'
name: DayDream Dental
nav: Providers
network: true
overview: 'DayDream Dental is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Dental, Billing, Revenue Cycle Management, Healthcare, and Insurance Verification.


  DayDream Dental''s developer surface includes engineering blog, support, signup flow, and 10 more developer resources.'
random_paper: 39
score:
  band: emerging
  composite: 15.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.42
      facet: regulatory
      mean: 16.6
      score: 13.8
      weight: 0.15
    base: 15.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.16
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
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 15.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 13.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/daydream/daydream-2026-07-25T211442.png
security:
- kind: domain-security
  name: DayDream Dental Domain Security
  slug: daydream-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: daydream
tags:
- Dental
- Billing
- Revenue Cycle Management
- Healthcare
- Insurance Verification
- Claims
- Dental Service Organization
website: https://www.daydream.dental
---
