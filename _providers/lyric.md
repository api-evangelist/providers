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
  url: https://lyric.tech/
- group: other
  title: ''
  type: Company
  url: https://lyric.tech/company
- group: company
  title: ''
  type: Blog
  url: https://lyric.tech/blogs-and-whitepapers
- group: commercial
  title: ''
  type: TermsOfService
  url: https://lyric.tech/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://lyric.tech/legal/privacy-policy
- group: auth
  href: https://artifacts.apis.io/lyric/security/lyric-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/lyric-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://security.lyric.tech/
- group: auth
  title: ''
  type: Security
  url: https://security.lyric.tech/
- group: auth
  href: https://artifacts.apis.io/lyric/security/lyric-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/lyric-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/lyric/security/lyric-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lyric-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/lyric/llms/lyric-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lyric-llms.txt
- group: commercial
  href: https://artifacts.apis.io/lyric/terms/lyric-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/lyric-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/lyric/privacy/lyric-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/lyric-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/lyric/eligibility/lyric-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/lyric-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/lyric/ai-preferences/lyric-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/lyric-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/lyric/data-license/lyric-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/lyric-data-license.yml
created: '2026-07-17'
description: Lyric is an AI-powered supply chain software company, founded in 2022 and backed by Insight Partners. Its Lyric Studio platform lets enterprises model, plan, and optimize their supply chains across four composable layers — Data (enterprise-grade data management and integrations), Algorithms (advanced supply chain science), Workflows (flexible, composable processes), and Models & Apps (ready-to-use applications). The platform spans network modeling, transportation optimization, inventory management, forecasting, routing, and scheduling. Lyric does not publish a public developer API surface; its product documentation at docs.lyric.tech is gated behind a Lyric Studio login. It does operate a public SafeBase security and trust portal documenting SOC 2, SOC 3, ISO/IEC 27001, GDPR, CCPA, CPRA, and CSA STAR Level 1 posture plus a responsible disclosure program.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/lyric.png
layout: provider
modified: '2026-07-20'
name: Lyric
nav: Providers
network: true
overview: 'Lyric is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Supply Chain, Logistics, Artificial Intelligence, and Optimization.


  Lyric''s developer surface includes engineering blog and 15 more developer resources.'
random_paper: 27
score:
  band: emerging
  composite: 17.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.59
      facet: regulatory
      mean: 15.1
      score: 25.7
      weight: 0.15
    base: 15.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.31
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 9.5
  previous_composite: 17.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lyric/lyric-2026-07-25T225759.png
security:
- kind: domain-security
  name: Lyric Domain Security
  slug: lyric-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Lyric Vulnerability Disclosure
  slug: lyric-vulnerability-disclosure
  summary_line: contact published
- kind: trust-center
  name: Lyric Trust Center
  slug: lyric-trust-center
  summary_line: SOC 2 (Type 2), SOC 3, ISO/IEC 27001, GDPR, CCPA, CPRA, CSA STAR Level 1
slug: lyric
tags:
- Company
- Supply Chain
- Logistics
- Artificial Intelligence
- Optimization
- Forecasting
- Enterprise Software
website: https://lyric.tech/
---
