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
  url: https://neo.tax
- group: company
  title: ''
  type: Blog
  url: https://www.neo.tax/blog
- group: operate
  title: ''
  type: Support
  url: https://help.neo.tax
- group: start
  title: ''
  type: SignUp
  url: https://app.neo.tax
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.neo.tax/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.neo.tax/legal/privacy-policy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.neo.tax/
- group: design
  href: https://artifacts.apis.io/neotax/lifecycle/neotax-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/neotax-lifecycle.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.neo.tax
- group: auth
  href: https://artifacts.apis.io/neotax/security/neotax-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/neotax-trust-center.yml
- group: auth
  title: ''
  type: Security
  url: https://www.neo.tax/security
- group: auth
  href: https://artifacts.apis.io/neotax/security/neotax-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/neotax-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/neotax/security/neotax-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/neotax-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/neotax/llms/neotax-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/neotax-llms.txt
- group: commercial
  href: https://artifacts.apis.io/neotax/terms/neotax-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/neotax-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/neotax/privacy/neotax-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/neotax-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/neotax/eligibility/neotax-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/neotax-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/neotax/ai-preferences/neotax-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/neotax-ai-preferences.yml
created: '2026-07-17'
description: Neo.Tax is an AI-powered tax automation platform that helps enterprises and their accounting teams generate audit-ready R&D tax credit studies, software capitalization (ASC 350-40), and R&D capitalization (IRC Section 174) documentation. The platform ingests engineering and financial data from tools like Jira, GitHub, payroll systems, and Workday and uses large language models and agentic AI to qualify projects under IRC Section 41, eliminating the manual surveys and interviews that traditionally drive R&D tax credit work. Neo.Tax is backed by GV and Uncork Capital and delivered as a closed enterprise SaaS product; it operates a customer application, a help center, a public status page, and a trust center (SOC 2 Type II, ISO/IEC 27001:2022, GDPR) but does not publish a public developer API, SDKs, or API documentation.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/neotax.png
layout: provider
modified: '2026-07-20'
name: Neo.Tax
nav: Providers
network: true
overview: 'Neo.Tax is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Enterprise, Tax, R&D Tax Credit, and Accounting.


  Neo.Tax''s developer surface includes engineering blog, support, signup flow, and 15 more developer resources.'
random_paper: 15
score:
  band: emerging
  composite: 19.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.44
      facet: regulatory
      mean: 15.1
      score: 24.7
      weight: 0.15
    base: 17.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.05
  coverage:
    artifact_dirs: 11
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
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 23.8
  previous_composite: 19.1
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
screenshot: https://apis.io/screenshots/neotax/neotax-2026-08-07T184855.png
security:
- kind: domain-security
  name: Neo.Tax Domain Security
  slug: neotax-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Neo.Tax Vulnerability Disclosure
  slug: neotax-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Neo.Tax Trust Center
  slug: neotax-trust-center
  summary_line: SOC 2, ISO 27001
slug: neotax
tags:
- Company
- Enterprise
- Tax
- R&D Tax Credit
- Accounting
- Fintech
- Compliance
- Artificial Intelligence
- Automation
website: https://neo.tax
---
