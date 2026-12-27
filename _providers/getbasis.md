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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: company
  title: ''
  type: Website
  url: https://www.getbasis.ai/
- group: company
  title: ''
  type: About
  url: https://www.getbasis.ai/about
- group: company
  title: ''
  type: Blog
  url: https://www.getbasis.ai/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.getbasis.ai/legal/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.getbasis.ai/legal/website-terms
- group: auth
  title: ''
  type: Security
  url: https://www.getbasis.ai/security
- group: auth
  title: ''
  type: Compliance
  url: https://www.getbasis.ai/security
- group: auth
  href: https://artifacts.apis.io/getbasis/security/getbasis-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/getbasis-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/getbasis/security/getbasis-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/getbasis-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/getbasis/security/getbasis-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/getbasis-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/getbasis/llms/getbasis-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/getbasis-llms.txt
- group: commercial
  href: https://artifacts.apis.io/getbasis/terms/getbasis-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/getbasis-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/getbasis/privacy/getbasis-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/getbasis-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/getbasis/compliance/getbasis-compliance.yml
  title: ''
  type: Attestations
  url: compliance/getbasis-compliance.yml
- group: other
  href: https://artifacts.apis.io/getbasis/eligibility/getbasis-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/getbasis-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/getbasis/ai-preferences/getbasis-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/getbasis-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/getbasis/data-license/getbasis-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/getbasis-data-license.yml
created: '2026-07-17'
description: Basis (getbasis.ai) is an AI-powered accounting platform that builds autonomous agents purpose-built for accountants. Its agents execute accounting workflows end-to-end across tax, audit, advisory, and client accounting services (CAS), shifting accounting professionals from doing the work to reviewing it. The company emphasizes enterprise-grade security and compliance for accounting firms — SOC 2 Type II, ISO 27001, and ISO 42001 certifications, AES-256 encryption, strict tenant isolation, and US-only hosting. Basis is backed by Khosla Ventures and was added to the API Evangelist network as a portfolio lead. It is a product company with no public developer API, SDK, or API reference at this time.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/getbasis.png
layout: provider
modified: '2026-07-19'
name: Getbasis
nav: Providers
network: true
overview: 'Getbasis is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Accounting, Artificial Intelligence, AI Agents, and Accounting Automation.


  Getbasis'' developer surface includes engineering blog and 16 more developer resources.'
random_paper: 10
score:
  band: emerging
  composite: 18.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.28
      facet: regulatory
      mean: 15.1
      score: 23.6
      weight: 0.15
    base: 17.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.29
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 9.5
  previous_composite: 18.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/getbasis/getbasis-2026-07-25T215722.png
security:
- kind: domain-security
  name: Getbasis Domain Security
  slug: getbasis-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: Getbasis Vulnerability Disclosure
  slug: getbasis-vulnerability-disclosure
  summary_line: contact published
- kind: trust-center
  name: Getbasis Trust Center
  slug: getbasis-trust-center
  summary_line: SOC 2 Type II, ISO 27001, ISO 42001
slug: getbasis
tags:
- Company
- Accounting
- Artificial Intelligence
- AI Agents
- Accounting Automation
- Fintech
- Tax
- Audit
website: https://www.getbasis.ai/
---
