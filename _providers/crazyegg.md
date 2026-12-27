---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 37.9
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: GraphQL API for managing and fetching Crazy Egg data for A/B tests, heatmaps, recordings, surveys and more. Requests are sent as HTTPS POST with a JSON body to https://api.crazyegg.com/api, authentica
  name: Crazy Egg Platform API
  slug: platform-api
- description: Server-side API for sending goal conversion events directly into Crazy Egg. Requests are HTTP POST with a JSON body (goalConversions) to https://track.crazyegg.com/api/v1, using an API key generated a
  name: Crazy Egg Conversion Tracking API
  slug: conversion-tracking-api
artifact_total: 10
common:
- group: operate
  href: https://artifacts.apis.io/crazyegg/rate-limits/crazyegg-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/crazyegg-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/crazyegg/plans/crazyegg-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/crazyegg-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/crazyegg/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/crazyegg/conventions/crazyegg-conventions.yml
  title: ''
  type: Conventions
  url: conventions/crazyegg-conventions.yml
- group: auth
  href: https://artifacts.apis.io/crazyegg/authentication/crazyegg-authentication.yml
  title: ''
  type: Authentication
  url: authentication/crazyegg-authentication.yml
- group: design
  href: https://artifacts.apis.io/crazyegg/lifecycle/crazyegg-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/crazyegg-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/crazyegg/errors/crazyegg-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/crazyegg-error-codes.yml
- group: design
  href: https://artifacts.apis.io/crazyegg/conformance/crazyegg-conformance.yml
  title: ''
  type: Conformance
  url: conformance/crazyegg-conformance.yml
- group: agent
  href: https://artifacts.apis.io/crazyegg/llms/crazyegg-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/crazyegg-llms.txt
- group: agent
  href: https://artifacts.apis.io/crazyegg/mcp/crazyegg-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/crazyegg-mcp.yml
- group: agent
  href: https://artifacts.apis.io/crazyegg/well-known/crazyegg-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/crazyegg-well-known.yml
- group: other
  href: https://artifacts.apis.io/crazyegg/hosts/crazyegg-hosts.yml
  title: ''
  type: Hosts
  url: hosts/crazyegg-hosts.yml
- group: build
  href: https://artifacts.apis.io/crazyegg/integrations/crazyegg-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/crazyegg-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/crazyegg/vendors/crazyegg-vendors.yml
  title: ''
  type: Vendors
  url: vendors/crazyegg-vendors.yml
- group: auth
  href: https://artifacts.apis.io/crazyegg/security/crazyegg-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/crazyegg-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.crazyegg.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.crazyegg.com/
- group: docs
  title: ''
  type: Documentation
  url: https://platform-api-docs.crazyegg.com/
- group: docs
  title: ''
  type: APIReference
  url: https://platform-api-docs.crazyegg.com/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://platform-api-docs.crazyegg.com/guides/getting-started
- group: operate
  title: ''
  type: Support
  url: https://support.crazyegg.com/
- group: company
  title: ''
  type: Blog
  url: https://www.crazyegg.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.crazyegg.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.crazyegg.com/signup
- group: start
  title: ''
  type: Login
  url: https://auth.app.crazyegg.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.crazyegg.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.crazyegg.com/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://status.crazyegg.com/
- group: auth
  title: ''
  type: TrustCenter
  url: https://app.vanta.com/crazyegg.com/trust/udggyjft4np6q4pjth9dj6
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/CrazyEgg
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/crazy-egg
- group: commercial
  href: https://artifacts.apis.io/crazyegg/terms/crazyegg-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/crazyegg-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/crazyegg/privacy/crazyegg-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/crazyegg-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/crazyegg/eligibility/crazyegg-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/crazyegg-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/crazyegg/ai-preferences/crazyegg-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/crazyegg-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/crazyegg/data-license/crazyegg-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/crazyegg-data-license.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://crazyegg.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://www.crazyegg.com/.well-known/agent-skills/index.json
created: '2026-11-04'
description: Crazy Egg is an all-in-one website analytics and optimization platform offering heatmap reports, session recordings, errors tracking, A/B testing, conversion funnels, surveys, popup CTAs and website AI agents. For developers it publishes a GraphQL Platform API (authenticated with a personal access token) for managing and fetching A/B test, heatmap, recording and survey data, a Conversion Tracking API, and an MCP server for connecting AI agents to Crazy Egg accounts.
image: https://platform-api-docs.crazyegg.com/img/social-card.png
layout: provider
mcp_servers:
- description: Official hosted Crazy Egg MCP server, documented on the Crazy Egg support site. It lets AI assistants (Claude, ChatGPT, Cursor, VS Code, Windsurf, Gemini CLI, Perplexity, Microsoft Copilot Studio) sta
  name: Crazy Egg MCP
  slug: crazy-egg-mcp
modified: '2026-11-04'
name: Crazy Egg
nav: Providers
network: true
overview: 'Crazy Egg is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Analytics, Heatmaps, Session Recording, and A/B Testing.


  Crazy Egg''s developer surface includes authentication, documentation, API reference, getting-started guide, support, engineering blog, pricing, and 31 more developer resources.'
plans:
- name: Crazy Egg Plans Pricing
  plan_count: 5
  slug: crazyegg-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 5
  name: Crazy Egg Rate Limits
  slug: crazyegg-rate-limits
score:
  band: strong
  composite: 55.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.04
      facet: regulatory
      mean: 15.1
      score: 22.0
      weight: 0.15
    base: 54.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.23
  coverage:
    artifact_dirs: 25
    catalog_earned: 61.0
    catalog_earned_first_party: 24.0
    catalog_gap: 54.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 18.2
    contract_quality: 40.2
    developer_ergonomics: 62.8
    discoverability: 85.0
    operational_transparency: 42.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 55.2
  provenance:
    conformance: first-party
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Crazy Egg Authentication
  slug: crazyegg-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Crazy Egg Domain Security
  slug: crazyegg-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: crazyegg-api
  slug: crazyegg-api
  url: https://artifacts.apis.io/crazyegg/skills/crazyegg-api.md
- name: crazyegg-script-install
  slug: crazyegg-script-install
  url: https://artifacts.apis.io/crazyegg/skills/crazyegg-script-install.md
- name: crazyegg-signup
  slug: crazyegg-signup
  url: https://artifacts.apis.io/crazyegg/skills/crazyegg-signup.md
slug: crazyegg
tags:
- Company
- Analytics
- Heatmaps
- Session Recording
- A/B Testing
- Conversion Optimization
- GraphQL
- MCP
website: https://www.crazyegg.com
---
