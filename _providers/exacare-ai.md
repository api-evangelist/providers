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
  url: https://www.exacare.com/
- group: company
  title: ''
  type: About
  url: https://www.exacare.com/about
- group: start
  title: ''
  type: Login
  url: https://app.exacare.com/
- group: operate
  title: ''
  type: Support
  url: https://exacare-knowledge-base.help.usepylon.com/
- group: company
  title: ''
  type: Blog
  url: https://www.exacare.com/resources/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.exacare.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.exacare.com/terms-of-service
- group: auth
  href: https://artifacts.apis.io/exacare-ai/security/exacare-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/exacare-ai-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.exacare.com/
- group: auth
  href: https://artifacts.apis.io/exacare-ai/security/exacare-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/exacare-ai-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/exacare-ai/llms/exacare-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/exacare-ai-llms.txt
- group: commercial
  href: https://artifacts.apis.io/exacare-ai/terms/exacare-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/exacare-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/exacare-ai/privacy/exacare-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/exacare-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/exacare-ai/compliance/exacare-ai-compliance.yml
  title: ''
  type: Attestations
  url: compliance/exacare-ai-compliance.yml
- group: other
  href: https://artifacts.apis.io/exacare-ai/eligibility/exacare-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/exacare-ai-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/exacare-ai/data-license/exacare-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/exacare-ai-data-license.yml
created: '2026-07-17'
description: ExaCare AI is a post-acute and senior care operations platform that applies AI to admissions, referral management, prior authorization, and reimbursement workflows across skilled nursing, home health, hospice, and assisted living providers. It reads inbound referral and admissions packets, extracts clinical and payer data, and automates the back-office work of accepting and reimbursing patients, with integrations into referral platforms, hospital systems, and EHRs. ExaCare is a private company backed by Insight Partners; it ships a customer web application and a Vanta-hosted Trust Center (HIPAA) but publishes no public developer API at this time.
image: https://exacare-logos.s3.amazonaws.com/ExaCare_Logo_Secondary_Dark_RGB.svg
layout: provider
modified: '2026-07-19'
name: ExaCare AI
nav: Providers
network: true
overview: 'ExaCare AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Post-Acute Care, Senior Care, and Skilled Nursing.


  ExaCare AI''s developer surface includes support, engineering blog, and 14 more developer resources.'
random_paper: 16
score:
  band: emerging
  composite: 16.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.72
      facet: regulatory
      mean: 12.1
      score: 7.3
      weight: 0.15
    base: 17.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.44
  coverage:
    artifact_dirs: 11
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
  previous_composite: 16.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/exacare-ai/exacare-ai-2026-07-25T214122.png
security:
- kind: domain-security
  name: ExaCare AI Domain Security
  slug: exacare-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: ExaCare AI Trust Center
  slug: exacare-ai-trust-center
  summary_line: HIPAA
slug: exacare-ai
tags:
- Company
- Healthcare
- Post-Acute Care
- Senior Care
- Skilled Nursing
- Home Care
- Hospice
- Electronic Health Records
- Artificial Intelligence
- Revenue Cycle
website: https://www.exacare.com/
---
