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
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/maxima/security/maxima-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/maxima-domain-security.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://maxima.ai/security
- group: auth
  title: ''
  type: Compliance
  url: https://maxima.ai/security
- group: auth
  href: https://artifacts.apis.io/maxima/security/maxima-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/maxima-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://maxima.ai/security
- group: agent
  href: https://artifacts.apis.io/maxima/llms/maxima-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/maxima-llms.txt
- group: company
  title: ''
  type: Website
  url: https://maxima.ai
- group: company
  title: ''
  type: About
  url: https://maxima.ai/about
- group: company
  title: ''
  type: Blog
  url: https://maxima.ai/blog
- group: company
  title: ''
  type: Careers
  url: https://maxima.ai/careers
- group: company
  title: ''
  type: Newsroom
  url: https://maxima.ai/newsroom
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://maxima.ai/legal/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://maxima.ai/legal/terms-of-service
- group: start
  title: ''
  type: Login
  url: https://app.maximahq.com/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/maximaai/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@MaximaAIOfficial
- group: commercial
  href: https://artifacts.apis.io/maxima/terms/maxima-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/maxima-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/maxima/privacy/maxima-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/maxima-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/maxima/compliance/maxima-compliance.yml
  title: ''
  type: Attestations
  url: compliance/maxima-compliance.yml
- group: other
  href: https://artifacts.apis.io/maxima/eligibility/maxima-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/maxima-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/maxima/ai-preferences/maxima-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/maxima-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/maxima/data-license/maxima-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/maxima-data-license.yml
created: '2026-07-17'
description: Maxima is an AI-native accounting and financial-close automation platform for enterprise finance teams. Its AI agents automate the core work of the accounting close — journal entries, cash coding, payroll entries, bank and balance-sheet reconciliations, flux (variance) analysis, and fixed-asset depreciation — while connecting natively to the systems finance teams already use (the company advertises 150+ integrations across ERPs, banks, and payroll providers). Maxima is an early-stage, enterprise-focused company backed by Kleiner Perkins. It was added to the API Evangelist network as a portfolio lead; as of this pass the company runs a corporate marketing site and a gated web application (app.maximahq.com) and does not publish a public developer API, developer portal, or machine-readable API surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/maxima.png
layout: provider
modified: '2026-07-20'
name: Maxima
nav: Providers
network: true
overview: 'Maxima is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Accounting, Financial Close, and Fintech.


  Maxima''s developer surface includes engineering blog, YouTube channel, and 20 more developer resources.'
random_paper: 37
score:
  band: emerging
  composite: 20.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.28
      facet: regulatory
      mean: 15.1
      score: 23.6
      weight: 0.15
    base: 19.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.6
  coverage:
    artifact_dirs: 11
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
    developer_ergonomics: 2.3
    discoverability: 57.1
    operational_transparency: 9.5
  previous_composite: 20.6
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
screenshot: https://apis.io/screenshots/maxima/maxima-2026-07-25T230449.png
security:
- kind: domain-security
  name: Maxima Domain Security
  slug: maxima-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Maxima Vulnerability Disclosure
  slug: maxima-vulnerability-disclosure
  summary_line: Hackerone · contact published
- kind: trust-center
  name: Maxima Trust Center
  slug: maxima-trust-center
  summary_line: SOC 1 Type 2, SOC 2 Type 2, ISO 42001
slug: maxima
tags:
- Company
- Artificial Intelligence
- Accounting
- Financial Close
- Fintech
- Automation
- Enterprise
- Agents
website: https://maxima.ai
---
