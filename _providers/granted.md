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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://grantedhealth.com
- group: start
  title: ''
  type: SignUp
  url: https://app.grantedhealth.com/get-started
- group: company
  title: ''
  type: Blog
  url: https://grantedhealth.com/blog
- group: operate
  title: ''
  type: Support
  url: https://grantedhealth.com/contact-us
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://grantedhealth.com/legal/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://grantedhealth.com/legal/terms
- group: auth
  href: https://artifacts.apis.io/granted/security/granted-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/granted-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://grantedhealth.com/security
- group: auth
  href: https://artifacts.apis.io/granted/security/granted-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/granted-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/granted/llms/granted-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/granted-llms.txt
- group: commercial
  href: https://artifacts.apis.io/granted/terms/granted-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/granted-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/granted/privacy/granted-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/granted-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/granted/compliance/granted-compliance.yml
  title: ''
  type: Attestations
  url: compliance/granted-compliance.yml
- group: other
  href: https://artifacts.apis.io/granted/eligibility/granted-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/granted-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/granted/ai-preferences/granted-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/granted-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/granted/data-license/granted-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/granted-data-license.yml
created: '2026-07-17'
description: Granted is an AI-plus-human healthcare navigation service that helps consumers reduce medical bills and manage health insurance. The platform detects billing errors (duplicate line items, up-coding, incorrect charges), finds unadvertised financial-assistance programs, negotiates discounts, optimizes insurance benefits, and manages claims communication across more than 1,300 insurance companies and patient portals. It runs on a success-based model that is free to use, charging only when it saves the user money (capped at $300 per bill or 10% of savings). Granted is a Forerunner Ventures portfolio company operating in the consumer health / medical-billing sector. It publishes a consumer web and iOS app rather than a public developer API.
image: https://framerusercontent.com/images/qZMRRcDUS6YdyrIXK73TiMrHzg.jpg
layout: provider
modified: '2026-07-19'
name: Granted
nav: Providers
network: true
overview: 'Granted is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health, Healthcare, Medical Billing, and Health Insurance.


  Granted''s developer surface includes signup flow, engineering blog, support, and 13 more developer resources.'
random_paper: 21
score:
  band: emerging
  composite: 18.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.06
      facet: regulatory
      mean: 12.1
      score: 12.5
      weight: 0.15
    base: 18.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.92
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 59.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 18.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 12.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/granted/granted-2026-07-25T220225.png
security:
- kind: domain-security
  name: Granted Domain Security
  slug: granted-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Granted Trust Center
  slug: granted-trust-center
  summary_line: SOC 2
slug: granted
tags:
- Company
- Health
- Healthcare
- Medical Billing
- Health Insurance
- Consumer
- Artificial Intelligence
website: https://grantedhealth.com
---
