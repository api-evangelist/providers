---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 47.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Shufti Pro Agentic Access
  operation_count: 3
  slug: shufti-pro-agentic-access
  summary_line: 3 operations · 2 acting
api_count: 1
apis:
- description: 'REST API for end-to-end identity verification including document verification, facial biometrics with liveness detection, address verification, AML screening against 1700+ watchlists, phone and email '
  name: Shufti Pro Verification API
  slug: verification-api
- description: Business verification API providing Know Your Business (KYB) checks from official registries, business AML screening, and Know Your Investor (KYI) services. Enables companies to verify business entiti
  name: Shufti Pro KYB API
  slug: kyb-api
- description: Anti-money laundering screening API covering 1700+ global watchlists, sanctions lists, PEP databases, and adverse media sources. Provides ongoing monitoring and batch screening for individuals and bus
  name: Shufti Pro AML Screening API
  slug: aml-screening-api
- description: Biometric authentication and re-verification API enabling face-based login and identity re-confirmation for returning users. Uses liveness detection to prevent spoofing and supports fast ID reusabilit
  name: Shufti Pro Biometric Authentication API
  slug: biometric-auth-api
- baseURL: https://api.shuftipro.com
  baseurl_source: declared
  description: The Status API from Shufti Pro — 2 operation(s) for status.
  name: Shufti Pro Status API
  slug: shufti-pro-status-api
- baseURL: https://api.shuftipro.com
  baseurl_source: declared
  description: The Verification API from Shufti Pro — 1 operation(s) for verification.
  name: Shufti Pro Verification API
  slug: shufti-pro-verification-api
artifact_total: 18
collections:
- collection_type: open
  name: Shufti Pro Verification Status API
  slug: open-shufti-pro-status-api
- collection_type: open
  name: Shufti Pro Status Verification API
  slug: open-shufti-pro-verification-api
- collection_type: open
  name: Shufti Pro Verification API
  slug: open-shuftipro
common:
- group: auth
  href: https://artifacts.apis.io/shufti-pro/security/shufti-pro-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/shufti-pro-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://shuftipro.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.shuftipro.com/
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/shuftipro
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/shufti-pro
- group: company
  title: ''
  type: Blog
  url: https://shuftipro.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://shuftipro.com/plans/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.shuftipro.com/
- group: other
  title: ''
  type: X
  url: https://x.com/shufti_pro
- group: commercial
  href: https://artifacts.apis.io/shufti-pro/plans/shufti-pro-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/shufti-pro-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/shufti-pro/rate-limits/shufti-pro-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/shufti-pro-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/shufti-pro/finops/shufti-pro-finops.yml
  title: ''
  type: FinOps
  url: finops/shufti-pro-finops.yml
- group: agent
  href: https://artifacts.apis.io/shufti-pro/agentic-access/shufti-pro-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/shufti-pro-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/shufti-pro/authentication/shufti-pro-authentication.yml
  title: ''
  type: Authentication
  url: authentication/shufti-pro-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/shuftipro
created: '2026-06-13'
description: Shufti Pro is an AI-powered identity verification platform offering a REST API for document verification, face biometrics, AML screening, business verification (KYB), and address verification. The platform supports 10,000+ document types across 230+ countries and territories, integrates with 1700+ AML watchlists, and provides mobile SDKs for Android, iOS, Flutter, and React Native.
finops:
- has_sources: false
  method: generated
  name: Shufti Pro Finops
  primary_unit: ''
  service_category: ''
  slug: shufti-pro-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/shufti-pro.png
jsonld:
- class_count: 18
  name: Shufti Pro Context
  property_count: 27
  slug: shufti-pro-context
layout: provider
mcp_servers:
- description: Remote MCP server at ai.shuftipro.com over HTTP.
  name: Shufti Pro MCP Server
  slug: shufti-pro
modified: '2026-08-08'
name: Shufti Pro
nav: Providers
network: true
overview: 'Shufti Pro publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Status API, Verification API, and 4 more. Tagged areas include Identity Verification, KYC, AML, KYB, and Face Biometrics.


  The Shufti Pro catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Shufti Pro''s developer surface includes documentation, engineering blog, pricing, authentication, and 11 more developer resources.'
plans:
- name: Shufti Pro Plans Pricing
  plan_count: 3
  slug: shufti-pro-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 4
  name: Shufti Pro Rate Limits
  slug: shufti-pro-rate-limits
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: Shufti Pro API Rules
  rule_count: 52
  severity_counts:
    error: 50
    hint: 0
    info: 1
    warn: 1
  slug: shufti-pro-rules
score:
  band: thin
  composite: 35.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.73
      facet: regulatory
      mean: 17.9
      score: 13.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 36.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.01
  coverage:
    artifact_dirs: 20
    catalog_earned: 58.5
    catalog_earned_first_party: 0.0
    catalog_gap: 56.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 13.6
    contract_quality: 65.1
    developer_ergonomics: 23.3
    discoverability: 75.0
    operational_transparency: 26.2
  previous_composite: 35.0
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: first-party
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 13.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/shufti-pro/shufti-pro-2026-06-20T193953.png
security:
- kind: authentication
  name: Shufti Pro Authentication
  slug: shufti-pro-authentication
  summary_line: http · 2 schemes
- kind: domain-security
  name: Shufti Pro Domain Security
  slug: shufti-pro-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: shufti-pro
tags:
- Identity Verification
- KYC
- AML
- KYB
- Face Biometrics
- Document Verification
- Address Verification
- Liveness Detection
- eIDV
- Compliance
- Fraud Prevention
website: https://shuftipro.com/
---
