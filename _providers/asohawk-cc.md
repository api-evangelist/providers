---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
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
    cli: false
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: MCP endpoint allowing AI agents to interact with ASOHawk services for App Store data management.
  name: ASOHawk MCP API
  slug: asohawk-mcp-api
artifact_total: 5
common:
- group: agent
  href: https://artifacts.apis.io/asohawk-cc/llms/asohawk-cc-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/asohawk-cc-llms.txt
- group: other
  href: https://artifacts.apis.io/asohawk-cc/hosts/asohawk-cc-hosts.yml
  title: ''
  type: Hosts
  url: hosts/asohawk-cc-hosts.yml
- group: other
  href: https://artifacts.apis.io/asohawk-cc/vendors/asohawk-cc-vendors.yml
  title: ''
  type: Vendors
  url: vendors/asohawk-cc-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://asohawk.cc/docs/faq
- group: auth
  href: https://artifacts.apis.io/asohawk-cc/security/asohawk-cc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/asohawk-cc-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://asohawk.cc/
- group: commercial
  title: ''
  type: Pricing
  url: https://asohawk.cc/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://asohawk.cc/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://asohawk.cc/privacy
- group: operate
  title: ''
  type: Support
  url: https://asohawk.cc/support
- group: operate
  title: ''
  type: Roadmap
  url: https://asohawk.cc/roadmap
- group: start
  title: ''
  type: SignUp
  url: https://asohawk.cc/signup
- group: commercial
  href: https://artifacts.apis.io/asohawk-cc/terms/asohawk-cc-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/asohawk-cc-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/asohawk-cc/privacy/asohawk-cc-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/asohawk-cc-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/asohawk-cc/eligibility/asohawk-cc-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/asohawk-cc-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/asohawk-cc/ai-preferences/asohawk-cc-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/asohawk-cc-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/asohawk-cc/data-license/asohawk-cc-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/asohawk-cc-data-license.yml
coverage:
  checked: '2026-11-02'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract is published; attempts to fetch typical spec URLs return redirects to login.
  evidence:
  - status: 307
    url: https://asohawk.cc/openapi.json
  reason: partner-login
  state: gated
created: '2026-11-01'
description: ASOHawk is an agent‑first App Store Optimization (ASO) platform for indie iOS developers. It provides AI‑driven keyword tracking, app store ranking monitoring, keyword difficulty analysis, and competitor tracking, all powered by a built‑in MCP server that lets your AI agent run ASO tasks on your behalf. A free plan is available. The service aims to simplify ASO by automating data collection and analysis, enabling developers to improve visibility and downloads without manual effort.
image: https://asohawk.cc/opengraph-image.jpg?opengraph-image.3pdqvgbx96211.jpg
layout: provider
modified: '2026-11-01'
name: ASOHawk
nav: Providers
network: true
overview: 'ASOHawk is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include ASO, Artificial Intelligence, iOS, Keyword Tracking, and App Store Optimization.


  ASOHawk''s developer surface includes documentation, pricing, support, signup flow, and 13 more developer resources.'
plans:
- name: ASOHawk Plans Pricing
  plan_count: 0
  slug: asohawk-cc-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 0
  name: ASOHawk Rate Limits
  slug: asohawk-cc-rate-limits
score:
  band: emerging
  composite: 16.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 17.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.35
  coverage:
    artifact_dirs: 27
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 73.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.3
  provenance:
    conformance: unknown
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/asohawk-cc/asohawk-cc-2026-12-08T193022.png
security:
- kind: authentication
  name: ASOHawk Authentication
  slug: asohawk-cc-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: ASOHawk Domain Security
  slug: asohawk-cc-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: asohawk-cc
tags:
- ASO
- Artificial Intelligence
- iOS
- Keyword Tracking
- App Store Optimization
- MCP
website: https://asohawk.cc/
---
