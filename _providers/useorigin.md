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
  type: Website
  url: https://useorigin.com
- group: company
  title: ''
  type: Blog
  url: https://useorigin.com/resources
- group: operate
  title: ''
  type: Support
  url: https://useoriginsupport.zendesk.com/hc/en-us
- group: start
  title: ''
  type: SignUp
  url: https://app.useorigin.com/sign-up
- group: start
  title: ''
  type: Login
  url: https://app.useorigin.com/authentication/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://useorigin.com/legal/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://useorigin.com/legal/privacy-policy
- group: auth
  href: https://artifacts.apis.io/useorigin/security/useorigin-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/useorigin-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.useorigin.com/
- group: design
  href: https://artifacts.apis.io/useorigin/conformance/useorigin-conformance.yml
  title: ''
  type: Conformance
  url: conformance/useorigin-conformance.yml
- group: agent
  href: https://artifacts.apis.io/useorigin/llms/useorigin-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/useorigin-llms.txt
- group: auth
  href: https://artifacts.apis.io/useorigin/security/useorigin-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/useorigin-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://useorigin.com/resources/blog
- group: commercial
  href: https://artifacts.apis.io/useorigin/terms/useorigin-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/useorigin-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/useorigin/privacy/useorigin-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/useorigin-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/useorigin/eligibility/useorigin-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/useorigin-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/useorigin/ai-preferences/useorigin-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/useorigin-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/useorigin/data-license/useorigin-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/useorigin-data-license.yml
created: '2026-07-17'
description: Origin (Blend Financial Inc. DBA Origin Financial) is a personal finance platform built around an SEC-regulated AI financial advisor, combining spending tracking, budgeting, investing, tax filing, estate planning, and couples money management in one app, and offering employers a financial wellness benefit. Account connections run through partners including Plaid, MX, and Mastercard. Origin is a consumer and employer product with no public developer API surface today.
image: https://cdn.prod.website-files.com/68acbc076b672f730e0c77b9/68da67a91d421250bd53d4f1_useorigin_icon_256.png
layout: provider
modified: '2026-07-21'
name: Origin Financial
nav: Providers
network: true
overview: 'Origin Financial is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Personal Finance, Financial Planning, and AI Advisor.


  Origin Financial''s developer surface includes engineering blog, support, signup flow, and 15 more developer resources.'
random_paper: 21
score:
  band: emerging
  composite: 16.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.05
      facet: regulatory
      mean: 15.1
      score: 15.4
      weight: 0.15
    base: 16.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.83
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 16.8
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    - jurisdiction: US
      standard: glba
    jurisdictions_satisfied: 2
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
screenshot: https://apis.io/screenshots/useorigin/useorigin-2026-09-02T165238.png
security:
- kind: domain-security
  name: Origin Financial Domain Security
  slug: useorigin-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Origin Financial Trust Center
  slug: useorigin-trust-center
  summary_line: SOC 2 Type II
slug: useorigin
tags:
- Company
- Fintech
- Personal Finance
- Financial Planning
- AI Advisor
- Investing
- Employee Benefits
website: https://useorigin.com
---
