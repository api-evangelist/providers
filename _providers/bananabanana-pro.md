---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 23.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Machine Control Protocol (MCP) providing tool list for AI generation.
  name: BananaBanana MCP
  slug: bananabanana-mcp
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/bananabanana-pro/plans/bananabanana-pro-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/bananabanana-pro-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/bananabanana-pro/llms/bananabanana-pro-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bananabanana-pro-llms.txt
- group: agent
  href: https://artifacts.apis.io/bananabanana-pro/mcp/bananabanana-pro-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/bananabanana-pro-mcp.yml
- group: agent
  href: https://artifacts.apis.io/bananabanana-pro/well-known/bananabanana-pro-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bananabanana-pro-well-known.yml
- group: other
  href: https://artifacts.apis.io/bananabanana-pro/hosts/bananabanana-pro-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bananabanana-pro-hosts.yml
- group: other
  href: https://artifacts.apis.io/bananabanana-pro/vendors/bananabanana-pro-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bananabanana-pro-vendors.yml
- group: auth
  href: https://artifacts.apis.io/bananabanana-pro/security/bananabanana-pro-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bananabanana-pro-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bananabanana.pro/
- group: company
  title: ''
  type: Blog
  url: https://bananabanana.pro/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://bananabanana.pro/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://bananabanana.pro/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://bananabanana.pro/privacy
- group: start
  title: ''
  type: SignUp
  url: https://bananabanana.pro/register
- group: start
  title: ''
  type: Login
  url: https://bananabanana.pro/
- group: commercial
  href: https://artifacts.apis.io/bananabanana-pro/terms/bananabanana-pro-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bananabanana-pro-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bananabanana-pro/privacy/bananabanana-pro-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bananabanana-pro-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/bananabanana-pro/eligibility/bananabanana-pro-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bananabanana-pro-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/bananabanana-pro/ai-preferences/bananabanana-pro-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/bananabanana-pro-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/bananabanana-pro/data-license/bananabanana-pro-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/bananabanana-pro-data-license.yml
created: '2026-11-02'
description: BananaBanana, operated by Rari LTD in Tbilisi, Georgia, offers metered access to AI image, video, and speech generation models from Google, OpenAI, Alibaba, and xAI. Users top up a balance; each generation deducts its price (images from $0.03, video from $0.10, speech from $1.00) with no subscription and balances never expire. The service is independent, not affiliated with Google, and supports crypto and card payments.
image: https://bananabanana.pro/logo-email.png
layout: provider
mcp_servers:
- description: Remote MCP server at bananabanana.pro.
  name: BananaBanana MCP Server
  slug: bananabanana-pro-mcp-yml
modified: '2026-11-02'
name: BananaBanana
nav: Providers
network: true
overview: 'BananaBanana is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Image Generation, Video Generation, Speech, and Crypto Payments.


  BananaBanana''s developer surface includes engineering blog, pricing, signup flow, and 16 more developer resources.'
plans:
- name: BananaBanana Plans Pricing
  plan_count: 1
  slug: bananabanana-pro-plans-pricing
random_paper: 0
score:
  band: emerging
  composite: 20.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.11
      facet: regulatory
      mean: 19.5
      score: 12.1
      weight: 0.15
    base: 21.58
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.47
  coverage:
    artifact_dirs: 17
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 20.5
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 12.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: BananaBanana Domain Security
  slug: bananabanana-pro-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: bananabanana-pro
tags:
- Artificial Intelligence
- Image Generation
- Video Generation
- Speech
- Crypto Payments
website: https://bananabanana.pro/
---
