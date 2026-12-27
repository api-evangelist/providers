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
- group: auth
  href: https://artifacts.apis.io/hadrius/security/hadrius-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hadrius-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.hadrius.com/
- group: start
  title: ''
  type: Login
  url: https://app.hadrius.com/auth/sign-in
- group: company
  title: ''
  type: Blog
  url: https://www.hadrius.com/insights
- group: operate
  title: ''
  type: Support
  url: mailto:hello@hadrius.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://app.hadrius.com/docs/Hadrius%20Terms%20of%20Service.pdf
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.hadrius.com/privacy-policy
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.hadrius.com/
- group: auth
  title: ''
  type: Compliance
  url: https://www.hadrius.com/security
- group: commercial
  href: https://artifacts.apis.io/hadrius/terms/hadrius-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/hadrius-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/hadrius/compliance/hadrius-compliance.yml
  title: ''
  type: Attestations
  url: compliance/hadrius-compliance.yml
- group: other
  href: https://artifacts.apis.io/hadrius/eligibility/hadrius-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/hadrius-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/hadrius/ai-preferences/hadrius-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/hadrius-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/hadrius/data-license/hadrius-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/hadrius-data-license.yml
created: '2026-07-17'
description: 'Hadrius is an AI-native compliance platform for SEC- and FINRA-regulated financial firms, including broker-dealers, registered investment advisors (RIAs), private funds, and compliance consultants. The platform consolidates multiple compliance functions into a single system of record with human governance: a testing program that automates compliance testing and audit reporting, AI-powered marketing review and content approval workflows, people oversight for personal trading, attestations and certifications, communications archiving that supervises email, chat, and social media with zero-retention AI, and account surveillance that monitors trades against restricted lists and blackout windows. Hadrius serves 500+ institutions managing over $5 trillion in AUM, raised a $22M Series A, and is backed by Y Combinator and CRV. The company is SOC 2 Type II and ISO 27001 certified and GDPR compliant. This profile currently documents no public developer API; it is maintained as a company
  record in the API Evangelist network.'
image: https://cdn.prod.website-files.com/68cc1547b84908e0d46952a8/6933593f975904a5c6208d0c_og-image.webp
layout: provider
modified: '2026-07-19'
name: Hadrius
nav: Providers
network: true
overview: 'Hadrius is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Compliance, RegTech, and Financial Services.


  Hadrius'' developer surface includes engineering blog, support, and 12 more developer resources.'
random_paper: 32
score:
  band: emerging
  composite: 17.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.04
      facet: regulatory
      mean: 20.6
      score: 20.9
      weight: 0.15
    base: 17.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.33
  coverage:
    artifact_dirs: 11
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
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 17.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hadrius/hadrius-2026-10-11T105418.png
security:
- kind: domain-security
  name: Hadrius Domain Security
  slug: hadrius-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Hadrius Trust Center
  slug: hadrius-trust-center
  summary_line: SOC 2 Type II, ISO 27001, GDPR
slug: hadrius
tags:
- Company
- Fintech
- Compliance
- RegTech
- Financial Services
- SEC
- FINRA
- Governance
- Risk and Compliance
website: https://www.hadrius.com/
---
