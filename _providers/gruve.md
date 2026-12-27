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
  url: https://gruve.ai
- group: company
  title: ''
  type: Blog
  url: https://gruve.ai/blog/
- group: company
  title: ''
  type: About
  url: https://gruve.ai/about-us/
- group: operate
  title: ''
  type: Support
  url: https://gruve.ai/contact-us/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://gruve.ai/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://gruve.ai/privacy-policy/
- group: auth
  href: https://artifacts.apis.io/gruve/security/gruve-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/gruve-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.gruve.ai/
- group: auth
  href: https://artifacts.apis.io/gruve/security/gruve-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gruve-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/gruve/llms/gruve-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gruve-llms.txt
- group: commercial
  href: https://artifacts.apis.io/gruve/terms/gruve-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/gruve-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/gruve/privacy/gruve-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/gruve-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/gruve/eligibility/gruve-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/gruve-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/gruve/ai-preferences/gruve-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/gruve-ai-preferences.yml
created: '2026-07-17'
description: Gruve Inc. is an AI-driven enterprise services and technology company that helps large organizations adopt and secure artificial intelligence. Its portfolio spans private AI infrastructure (PulseAI, deployable in under two weeks for data sovereignty), AI-powered cybersecurity (AI SOC, digital forensics and incident response, and managed AI security services), Data & AI strategy and infrastructure, and Customer Experience delivered on Salesforce. Gruve targets enterprises of roughly 5,000 to 50,000 employees and serves CXOs, IT, security, and data leaders globally. Backed by Mayfield, the company operates a public trust center (SafeBase by Drata) attesting SOC 2 Type 2, ISO/IEC 27001:2022, and ISO/IEC 42001:2023. This is a company/provider record in the API Evangelist network; Gruve is a services and platform provider and does not currently publish a public developer API surface.
image: https://gruve.ai/wp-content/uploads/2026/01/gruve-logo-white-tagline.svg
layout: provider
modified: '2026-07-19'
name: Gruve
nav: Providers
network: true
overview: 'Gruve is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, AI Infrastructure, Cybersecurity, and Security Operations.


  Gruve''s developer surface includes engineering blog, support, and 12 more developer resources.'
random_paper: 33
score:
  band: emerging
  composite: 15.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    base: 15.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.34
  coverage:
    artifact_dirs: 10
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
    operational_transparency: 0.0
  previous_composite: 15.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gruve/gruve-2026-07-25T220407.png
security:
- kind: domain-security
  name: Gruve Domain Security
  slug: gruve-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Gruve Trust Center
  slug: gruve-trust-center
  summary_line: SOC 2 Type 2, ISO/IEC 27001:2022, ISO/IEC 42001:2023
slug: gruve
tags:
- Company
- Artificial Intelligence
- AI Infrastructure
- Cybersecurity
- Security Operations
- Digital Forensics
- Data and AI
- Customer Experience
- Salesforce
- Enterprise Services
- Managed Service
website: https://gruve.ai
---
