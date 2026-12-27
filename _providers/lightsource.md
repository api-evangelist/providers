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
  url: https://lightsource.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.lightsource.ai/public/en/
- group: operate
  title: ''
  type: Support
  url: https://lightsource.ai/contact
- group: company
  title: ''
  type: Blog
  url: https://lightsource.ai/blog
- group: start
  title: ''
  type: Login
  url: https://app.lightsource.ai/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://lightsource.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://lightsource.ai/privacypolicy
- group: auth
  title: ''
  type: Security
  url: https://lightsource.ai/security
- group: auth
  title: ''
  type: Compliance
  url: https://lightsource.ai/security
- group: operate
  title: ''
  type: StatusPage
  url: https://status.lightsource.ai/
- group: agent
  href: https://artifacts.apis.io/lightsource/llms/lightsource-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lightsource-llms.txt
- group: design
  href: https://artifacts.apis.io/lightsource/lifecycle/lightsource-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/lightsource-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/lightsource/conformance/lightsource-conformance.yml
  title: ''
  type: Conformance
  url: conformance/lightsource-conformance.yml
- group: auth
  href: https://artifacts.apis.io/lightsource/security/lightsource-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lightsource-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/lightsource/security/lightsource-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/lightsource-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/lightsource/security/lightsource-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/lightsource-trust-center.yml
- group: other
  href: https://artifacts.apis.io/lightsource/compliance/lightsource-compliance.yml
  title: ''
  type: Attestations
  url: compliance/lightsource-compliance.yml
created: '2026-07-17'
description: LightSource is an AI-native direct materials procurement platform that connects engineering, procurement, and suppliers across the full sourcing lifecycle from concept to award. The product automates RFX creation and distribution, AI-assisted bid analysis, supplier collaboration and quote normalization across custom quote formats, and ongoing cost tracking, with more than 20,000 suppliers live on the network. It is sold to procurement and supply-chain teams in automotive, electronics, chemicals, medical devices, construction, and forest products, and the company reports sourcing cost reductions of 3-25% for customers including Time Manufacturing (Versalift), Arxada, BRP, and Canada Goose. LightSource is SOC 2 Type 2 attested and supports SSO and role-based access control. As of July 2026 the company publishes no public API, developer portal, or OpenAPI specification; its docs host is an end-user and supplier help center.
image: https://lightsource.ai/favicon.ico
layout: provider
modified: '2026-07-19'
name: LightSource
nav: Providers
network: true
overview: 'LightSource is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Procurement, Supply Chain, Sourcing, and Direct Materials.


  LightSource''s developer surface includes documentation, support, engineering blog, and 14 more developer resources.'
random_paper: 33
score:
  band: emerging
  composite: 15.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.41
      facet: regulatory
      mean: 15.1
      score: 17.8
      weight: 0.15
    base: 14.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.17
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 55.4
    operational_transparency: 7.1
  previous_composite: 15.2
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lightsource/lightsource-2026-07-25T225134.png
security:
- kind: domain-security
  name: LightSource Domain Security
  slug: lightsource-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: LightSource Vulnerability Disclosure
  slug: lightsource-vulnerability-disclosure
  summary_line: contact published
- kind: trust-center
  name: LightSource Trust Center
  slug: lightsource-trust-center
  summary_line: SOC 2 Type 2
slug: lightsource
tags:
- Company
- Procurement
- Supply Chain
- Sourcing
- Direct Materials
- Manufacturing
- Artificial Intelligence
- Enterprise Software
website: https://lightsource.ai/
---
