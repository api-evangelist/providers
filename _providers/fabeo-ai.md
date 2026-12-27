---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Open access
  onboarding: open
  pricing: freemium
  public: true
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: false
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Fabeo MCP API enables integration with Claude and ChatGPT assistants to generate videos via the Fabeo server.
  name: Fabeo MCP API
  slug: fabeo-mcp-api
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/fabeo-ai/plans/fabeo-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fabeo-ai-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/fabeo-ai/llms/fabeo-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fabeo-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/fabeo-ai/well-known/fabeo-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fabeo-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/fabeo-ai/hosts/fabeo-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fabeo-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/fabeo-ai/vendors/fabeo-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fabeo-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/fabeo-ai/security/fabeo-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fabeo-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fabeo.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://fabeo.ai/mcp
- group: docs
  title: ''
  type: Documentation
  url: https://fabeo.ai/mcp
- group: start
  title: ''
  type: GettingStarted
  url: https://fabeo.ai/register
- group: operate
  title: ''
  type: Support
  url: https://fabeo.ai/contact
- group: company
  title: ''
  type: Blog
  url: https://fabeo.ai/blogs
- group: commercial
  title: ''
  type: Pricing
  url: https://fabeo.ai/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://fabeo.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fabeo.ai/privacy
- group: start
  title: ''
  type: SignUp
  url: https://fabeo.ai/register
- group: start
  title: ''
  type: Login
  url: https://fabeo.ai/login
- group: docs
  title: ''
  type: APIReference
  url: https://mcp.fabeo.ai/mcp
- group: commercial
  href: https://artifacts.apis.io/fabeo-ai/terms/fabeo-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/fabeo-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/fabeo-ai/privacy/fabeo-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/fabeo-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/fabeo-ai/eligibility/fabeo-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/fabeo-ai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/fabeo-ai/ai-preferences/fabeo-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/fabeo-ai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/fabeo-ai/data-license/fabeo-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/fabeo-ai-data-license.yml
coverage:
  checked: '2026-11-07'
  detail: API endpoints require authentication; attempts to fetch OpenAPI or GraphQL specs returned 401.
  evidence:
  - status: 401
    url: https://mcp.fabeo.ai/graphql
  - status: 401
    url: https://mcp.fabeo.ai/mcp
  reason: auth-required
  state: gated
created: '2026-11-07'
description: Fabeo is an AI-powered video generation platform that transforms text prompts into client-ready videos. It automates script writing, voice recording, scene rendering, and final editing, offering plans from a free tier with watermarks to enterprise options priced per rendered minute. Built for agencies and teams, Fabeo integrates via an MCP server for Claude and ChatGPT, enabling seamless video creation within AI assistants.
image: https://fabeo.ai/web-app-manifest-512x512.png
layout: provider
modified: '2026-11-07'
name: Fabeo
nav: Providers
network: true
overview: 'Fabeo is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Video Generation, Agency Tools, Automation, and Creative.


  Fabeo''s developer surface includes documentation, getting-started guide, support, engineering blog, pricing, signup flow, API reference, and 16 more developer resources.'
plans:
- name: Fabeo Plans Pricing
  plan_count: 4
  slug: fabeo-ai-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 0
  name: Fabeo Rate Limits
  slug: fabeo-ai-rate-limits
score:
  band: thin
  composite: 30.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.57
      facet: regulatory
      mean: 17.9
      score: 14.1
      weight: 0.15
    base: 30.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.21
  coverage:
    artifact_dirs: 28
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 40.7
    discoverability: 73.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 30.2
  provenance:
    conformance: unknown
    mcp: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Fabeo Authentication
  slug: fabeo-ai-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Fabeo Domain Security
  slug: fabeo-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: fabeo-ai
tags:
- Artificial Intelligence
- Video Generation
- Agency Tools
- Automation
- Creative
website: https://fabeo.ai/
---
