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
  href: https://artifacts.apis.io/transcrypts/security/transcrypts-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/transcrypts-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.transcrypts.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.transcrypts.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.transcrypts.com/news
- group: operate
  title: ''
  type: Support
  url: https://www.transcrypts.com/support-center
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.transcrypts.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.transcrypts.com/terms-of-service
- group: start
  title: ''
  type: Login
  url: https://app.transcrypts.com/
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.delve.co/transcrypts
- group: auth
  title: ''
  type: Compliance
  url: https://trust.delve.co/transcrypts
- group: commercial
  href: https://artifacts.apis.io/transcrypts/terms/transcrypts-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/transcrypts-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/transcrypts/privacy/transcrypts-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/transcrypts-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/transcrypts/compliance/transcrypts-compliance.yml
  title: ''
  type: Attestations
  url: compliance/transcrypts-compliance.yml
- group: other
  href: https://artifacts.apis.io/transcrypts/eligibility/transcrypts-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/transcrypts-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/transcrypts/ai-preferences/transcrypts-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/transcrypts-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/transcrypts/data-license/transcrypts-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/transcrypts-data-license.yml
created: '2026-07-17'
description: TransCrypts is a blockchain-based identity and credential verification platform that lets individuals own, encrypt, and share verified records — employment and income history, background checks, and (with HIPAA certification) health and education credentials — directly with employers, background checkers, and other verifiers. Encrypted data is stored off-chain while cryptographic hashes are anchored on-chain, so users can prove authenticity without exposing personal data. The company reports 5M+ verifications across 4M+ users and 450+ enterprise clients, and connects to HR and payroll systems such as ADP, BambooHR, and Namely. It raised a $15M seed round led by Pantera Capital, with Techstars, Lightspeed Faction, Alpha Edison, Motley Fool Ventures, Mark Cuban, and Protocol Labs participating.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/transcrypts.png
layout: provider
modified: '2026-07-21'
name: TransCrypts
nav: Providers
network: true
overview: 'TransCrypts is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cryptocurrency, Blockchain, Identity, and Verification.


  TransCrypts'' developer surface includes pricing, engineering blog, support, and 13 more developer resources.'
random_paper: 29
score:
  band: minimal
  composite: 10.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.98
      facet: regulatory
      mean: 18.8
      score: 5.6
      weight: 0.15
    base: 12.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.8
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 10.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 5.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/transcrypts/transcrypts-2026-09-02T164122.png
security:
- kind: domain-security
  name: TransCrypts Domain Security
  slug: transcrypts-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: TransCrypts Trust Center
  slug: transcrypts-trust-center
  summary_line: HIPAA
slug: transcrypts
tags:
- Company
- Cryptocurrency
- Blockchain
- Identity
- Verification
- Credentials
- Background Checks
- Employment Verification
- Self-Sovereign Data
- HIPAA
website: https://www.transcrypts.com/
---
