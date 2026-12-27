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
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
  score: 1.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Website
  url: https://www.brightline.com
- group: company
  title: ''
  type: Blog
  url: https://www.brightline.com/learning-hub/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.brightline.com/pricing/self-pay/
- group: operate
  title: ''
  type: Support
  url: https://www.brightline.com/learning-hub/faqs/
- group: start
  title: ''
  type: Login
  url: https://app.hellobrightline.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.brightline.com/policies-and-terms/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.brightline.com/policies-and-terms/privacy-policy/
- group: agent
  href: https://artifacts.apis.io/brightline/llms/brightline-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/brightline-llms.txt
- group: auth
  href: https://artifacts.apis.io/brightline/security/brightline-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/brightline-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/brightline/terms/brightline-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/brightline-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/brightline/privacy/brightline-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/brightline-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/brightline/eligibility/brightline-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/brightline-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/brightline/ai-preferences/brightline-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/brightline-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/brightline/data-license/brightline-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/brightline-data-license.yml
created: '2026-07-17'
description: Brightline is an award-winning pediatric mental health practice delivering therapy, psychiatry (including medication management), and psychological testing for children and adolescents up to age 18, using an evidence-based, family-focused model that begins with a structured diagnostic evaluation. It treats anxiety, OCD, ADHD, disruptive behavioral disorders, depression, trauma, grief, and autism-spectrum symptoms via in-person clinics in New York and telehealth across NY, NJ, CT, MA, and WA, and operates BrightLife Kids, a free California state-funded behavioral health program for families with children up to age 12. Surfaced as a portfolio company of GV and Threshold Ventures; Brightline is a consumer/clinical healthcare provider with no public developer API surface at this time.
image: https://www.brightline.com/og/84Q9YxMvuQ6ba4H9jHbOF.jpg
layout: provider
modified: '2026-07-18'
name: Brightline
nav: Providers
network: true
overview: 'Brightline is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Life Sciences, Health, Mental Health, and Pediatrics.


  Brightline''s developer surface includes engineering blog, pricing, support, and 11 more developer resources.'
random_paper: 24
score:
  band: emerging
  composite: 16.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 12.1
      score: 8.7
      weight: 0.15
    base: 17.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.65
  coverage:
    artifact_dirs: 10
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
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 16.7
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
screenshot: https://apis.io/screenshots/brightline/brightline-2026-07-25T203848.png
security:
- kind: domain-security
  name: Brightline Domain Security
  slug: brightline-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: brightline
tags:
- Company
- Life Sciences
- Health
- Mental Health
- Pediatrics
- Telehealth
- Behavioral Health
- Healthcare
website: https://www.brightline.com
---
