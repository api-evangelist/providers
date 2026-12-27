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
  url: https://www.ivo.ai
- group: company
  title: ''
  type: Blog
  url: https://www.ivo.ai/blog
- group: start
  title: ''
  type: Login
  url: https://app.ivo.ai
- group: operate
  title: ''
  type: Support
  url: https://www.ivo.ai/contact-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ivo.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ivo.ai/privacy
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.ivo.ai
- group: auth
  href: https://artifacts.apis.io/ivo/security/ivo-trust-center.yml
  title: ''
  type: Compliance
  url: security/ivo-trust-center.yml
- group: design
  href: https://artifacts.apis.io/ivo/conformance/ivo-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ivo-conformance.yml
- group: auth
  title: ''
  type: Security
  url: https://trust.ivo.ai/resources?s=a7t7bsi1jpndd9qj122kha&name=responsible-disclosure-policy
- group: auth
  href: https://artifacts.apis.io/ivo/security/ivo-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/ivo-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/ivo/well-known/ivo-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/ivo-security.txt
- group: agent
  href: https://artifacts.apis.io/ivo/well-known/ivo-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ivo-well-known.yml
- group: auth
  href: https://artifacts.apis.io/ivo/security/ivo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ivo-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/ivo/llms/ivo-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ivo-llms.txt
- group: commercial
  href: https://artifacts.apis.io/ivo/terms/ivo-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ivo-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ivo/privacy/ivo-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ivo-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/ivo/compliance/ivo-compliance.yml
  title: ''
  type: Attestations
  url: compliance/ivo-compliance.yml
- group: other
  href: https://artifacts.apis.io/ivo/eligibility/ivo-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ivo-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/ivo/ai-preferences/ivo-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/ivo-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/ivo/data-license/ivo-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/ivo-data-license.yml
created: '2026-07-17'
description: 'Ivo (Ivo AI, Inc., formerly Latch) is an AI-powered contract intelligence platform built for in-house legal teams at enterprises. Founded in 2022 and headquartered in San Francisco, Ivo delivers three integrated products that share one AI engine: Ivo Review (a Microsoft Word add-in that applies a company''s playbooks clause-by-clause to produce surgical redlines), Ivo Assistant (an agentic AI for drafting, cross-contract Q&A, and legal research) and Ivo Intelligence (an AI-native repository, powered by its AiRE engine, that turns existing contract libraries into queryable business intelligence). Customers include Uber, Shopify, IBM, Atlassian, Canva, Reddit and Pinterest. Ivo is enterprise-only with custom pricing and no public developer API; it publishes a canonical llms.txt, a Trust Center (SOC 2 Type II, ISO 27001:2022, GDPR, CCPA), and a responsible-disclosure security.txt.'
image: https://cdn.prod.website-files.com/65f4b30742f9be11e8959d5c/696ef34a6829192b4c87450e_OG%20Image%20-%20main.jpg
layout: provider
modified: '2026-07-19'
name: Ivo
nav: Providers
network: true
overview: 'Ivo is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Legal AI, Contract Review, Contract Intelligence, and Legal Tech.


  Ivo''s developer surface includes engineering blog, support, and 19 more developer resources.'
random_paper: 14
score:
  band: emerging
  composite: 21.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.88
      facet: regulatory
      mean: 15.1
      score: 27.6
      weight: 0.15
    base: 19.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.64
  coverage:
    artifact_dirs: 15
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 21.6
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ivo/ivo-2026-07-25T223048.png
security:
- kind: domain-security
  name: Ivo Domain Security
  slug: ivo-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Ivo Vulnerability Disclosure
  slug: ivo-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Ivo Trust Center
  slug: ivo-trust-center
  summary_line: SOC 2 Type II, ISO 27001:2022, GDPR, CCPA
slug: ivo
tags:
- Company
- Legal AI
- Contract Review
- Contract Intelligence
- Legal Tech
- Contract Lifecycle Management
- Redlining
- Enterprise
- AI Agents
website: https://www.ivo.ai
---
