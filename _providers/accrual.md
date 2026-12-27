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
artifact_total: 3
common:
- group: company
  title: ''
  type: Website
  url: https://www.accrual.com
- group: company
  title: ''
  type: About
  url: https://www.accrual.com/about
- group: company
  title: ''
  type: Blog
  url: https://www.accrual.com/insights
- group: operate
  title: ''
  type: Support
  url: https://www.accrual.com/contact
- group: start
  title: ''
  type: SignUp
  url: https://app.accrual.com
- group: start
  title: ''
  type: Login
  url: https://app.accrual.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://auth.accrual.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://auth.accrual.com/legal/privacy
- group: auth
  title: ''
  type: Security
  url: https://www.accrual.com/security
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.accrual.com
- group: auth
  title: ''
  type: Compliance
  url: https://www.accrual.com/security
- group: auth
  href: https://artifacts.apis.io/accrual/security/accrual-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/accrual-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/accrual/security/accrual-trust-center.yml
  title: Trust Center artifact
  type: TrustCenter
  url: security/accrual-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/accrual/security/accrual-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/accrual-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/accrual/llms/accrual-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/accrual-llms.txt
- group: commercial
  href: https://artifacts.apis.io/accrual/terms/accrual-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/accrual-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/accrual/privacy/accrual-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/accrual-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/accrual/compliance/accrual-compliance.yml
  title: ''
  type: Attestations
  url: compliance/accrual-compliance.yml
- group: other
  href: https://artifacts.apis.io/accrual/eligibility/accrual-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/accrual-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/accrual/ai-preferences/accrual-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/accrual-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/accrual/data-license/accrual-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/accrual-data-license.yml
created: '2026-07-17'
description: Accrual is an augmented accounting intelligence platform for accounting firms and growing service businesses, offering what it calls the complete accounting workspace spanning engagement management, document intake, data processing, tax return generation, assurance workflows, and client collaboration. Backed by General Catalyst, the company emphasizes secure, US-hosted infrastructure with AES-256 encryption at rest, TLS in transit, data isolation, and SOC 2 Type II attestation, and states that customer data is not used to train AI models. Accrual does not publish a public API or developer program at this time; this profile captures the company identity and its published security posture.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/accrual.png
layout: provider
modified: '2026-07-17'
name: Accrual
nav: Providers
network: true
overview: 'Accrual is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Accounting, Tax, and Assurance.


  Accrual''s developer surface includes engineering blog, support, signup flow, and 18 more developer resources.'
random_paper: 11
score:
  band: emerging
  composite: 18.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.44
      facet: regulatory
      mean: 15.1
      score: 24.7
      weight: 0.15
    base: 16.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.14
  coverage:
    artifact_dirs: 13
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
    discoverability: 55.4
    operational_transparency: 9.5
  previous_composite: 18.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/accrual/accrual-2026-08-07T160849.png
security:
- kind: domain-security
  name: Accrual Domain Security
  slug: accrual-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Accrual Vulnerability Disclosure
  slug: accrual-vulnerability-disclosure
  summary_line: contact published
- kind: trust-center
  name: Accrual Trust Center
  slug: accrual-trust-center
  summary_line: SOC 2 Type II
slug: accrual
tags:
- Company
- Fintech
- Accounting
- Tax
- Assurance
- Accounting Software
- Artificial Intelligence
- Software-as-a-Service
website: https://www.accrual.com
---
