---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 8.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Read‑only MCP API providing revenue, churn, profit, user metrics, error rates and AI costs across connected apps.
  name: SoulStack MCP API
  slug: soulstack-mcp-api
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/soulstack-app/plans/soulstack-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/soulstack-app-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/soulstack-app/llms/soulstack-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/soulstack-app-llms.txt
- group: agent
  href: https://artifacts.apis.io/soulstack-app/mcp/soulstack-app-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/soulstack-app-mcp.yml
- group: auth
  href: https://artifacts.apis.io/soulstack-app/well-known/soulstack-app-soulstack-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/soulstack-app-soulstack-security.txt
- group: auth
  href: https://artifacts.apis.io/soulstack-app/well-known/soulstack-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/soulstack-app-security.txt
- group: agent
  href: https://artifacts.apis.io/soulstack-app/well-known/soulstack-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/soulstack-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/soulstack-app/hosts/soulstack-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/soulstack-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/soulstack-app/vendors/soulstack-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/soulstack-app-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.soulstack.app/terms
- group: auth
  title: ''
  type: Security
  url: https://www.soulstack.app/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.soulstack.app/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.soulstack.app/pricing
- group: start
  title: ''
  type: Login
  url: https://www.soulstack.app/login
- group: docs
  title: ''
  type: Documentation
  url: https://www.soulstack.app/docs/mcp
- group: auth
  href: https://artifacts.apis.io/soulstack-app/security/soulstack-app-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/soulstack-app-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/soulstack-app/security/soulstack-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/soulstack-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://soulstack.app/
coverage:
  checked: '2026-11-25'
  detail: Provider documentation lists the MCP API but no machine‑readable OpenAPI, GraphQL, AsyncAPI or other contract is publicly available.
  evidence:
  - status: 200
    url: https://www.soulstack.app/docs/mcp
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-25'
description: SoulStack is a SaaS dashboard that aggregates revenue, churn, profit, user metrics, error rates, and AI costs across multiple applications. It scores each app from 0 to 100, highlighting which needs attention first. The platform connects to Stripe, Paddle, RevenueCat, Adapty, App Store Connect, Google Play, AdMob, AdSense, PostHog, Sentry, OpenAI, Anthropic, OpenRouter, and Supabase, offering free and paid plans.
image: https://www.soulstack.app/opengraph-image
layout: provider
mcp_servers:
- description: Remote MCP server at www.soulstack.app.
  name: SoulStack MCP Server
  slug: soulstack-app-mcp-yml
modified: '2026-11-25'
name: SoulStack
nav: Providers
network: true
overview: 'SoulStack is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Software-as-a-Service, Dashboards, Analytics, Fintech, and Startups.


  SoulStack''s developer surface includes pricing, documentation, and 15 more developer resources.'
plans:
- name: SoulStack Plans Pricing
  plan_count: 3
  slug: soulstack-app-plans-pricing
random_paper: 31
score:
  band: emerging
  composite: 25.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.02
      facet: regulatory
      mean: 15.1
      score: 21.9
      weight: 0.15
    base: 23.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.96
  coverage:
    artifact_dirs: 9
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 85.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 25.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: SoulStack Domain Security
  slug: soulstack-app-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
- kind: vulnerability-disclosure
  name: SoulStack Vulnerability Disclosure
  slug: soulstack-app-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: soulstack-app
tags:
- Software-as-a-Service
- Dashboards
- Analytics
- Fintech
- Startups
website: https://soulstack.app/
---
