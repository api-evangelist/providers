---
access_model:
  confidence: high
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
  - rate-limits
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
    auth_clarity: bearer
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
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 8.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Official read-only MCP agent surface for the Shelter budgeting product — ten tools covering status, runway, forecast, alerts, opportunities, context, affordability, coaching, and Guardian Q&A, shipped
  name: Shelter MCP
  slug: shelter-mcp
artifact_total: 10
common:
- group: operate
  href: https://artifacts.apis.io/shelter-money/rate-limits/shelter-money-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/shelter-money-rate-limits.yml
- group: company
  title: ''
  type: Website
  url: https://shelter.money
- group: start
  title: ''
  type: DeveloperPortal
  url: https://shelter.money/developers
- group: agent
  href: https://artifacts.apis.io/shelter-money/well-known/shelter-money-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/shelter-money-well-known.yml
- group: auth
  href: https://artifacts.apis.io/shelter-money/well-known/shelter-money-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/shelter-money-security.txt
- group: agent
  href: https://artifacts.apis.io/shelter-money/llms/shelter-money-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/shelter-money-llms.txt
- group: auth
  href: https://artifacts.apis.io/shelter-money/security/shelter-money-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/shelter-money-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/shelter-money/security/shelter-money-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/shelter-money-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/shelter-money/security/shelter-money-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/shelter-money-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/shelter-money/security/shelter-money-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/shelter-money-domain-security.yml
- group: build
  href: https://artifacts.apis.io/shelter-money/packages/shelter-money-packages.yml
  title: ''
  type: Packages
  url: packages/shelter-money-packages.yml
- group: build
  href: https://artifacts.apis.io/shelter-money/packages/shelter-money-packages.yml
  title: ''
  type: SDKs
  url: packages/shelter-money-packages.yml
- group: commercial
  href: https://artifacts.apis.io/shelter-money/plans/shelter-money-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/shelter-money-plans-pricing.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://shelter.money/pricing
- group: operate
  title: ''
  type: Support
  url: https://shelter.money/support
- group: company
  title: ''
  type: Blog
  url: https://shelter.money/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://shelter.money/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://shelter.money/terms
- group: start
  title: ''
  type: SignUp
  url: https://shelter.money/sign-up
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/nextauralabs
- group: commercial
  href: https://artifacts.apis.io/shelter-money/terms/shelter-money-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/shelter-money-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/shelter-money/privacy/shelter-money-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/shelter-money-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/shelter-money/compliance/shelter-money-compliance.yml
  title: ''
  type: Attestations
  url: compliance/shelter-money-compliance.yml
- group: other
  href: https://artifacts.apis.io/shelter-money/eligibility/shelter-money-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/shelter-money-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/shelter-money/ai-preferences/shelter-money-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/shelter-money-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/shelter-money/data-license/shelter-money-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/shelter-money-data-license.yml
created: '2026-09-07'
description: Shelter is a read-only AI money guardian from Nextaura Labs that connects to a user's financial accounts through Plaid and publishes a 30-day cash-flow forecast, safe-to-spend and affordability checks, bill and subscription detection, and low-balance alerts. Its agent surface is an official open-source MCP server (npm @shelter.money/mcp, ten read-only tools with an MCP-registry server.json) backed by a scoped-API-key Agent API; the documented API host api.shelter.money was NXDOMAIN at probe time (2026-09-07), so the live API could not be reached.
finops:
- has_sources: true
  method: derived
  name: Shelter Finops
  primary_unit: ''
  service_category: ''
  slug: shelter-money-finops
  template: true
layout: provider
mcp_servers:
- description: Official, open-source (MIT) read-only MCP server connecting Claude, Codex, Cursor and other MCP-compatible agents to scoped financial context from a user's own Shelter account — forecasts, runway, ale
  name: Shelter MCP Server
  slug: shelter-mcp-server
modified: '2026-09-07'
name: Shelter
nav: Providers
network: true
overview: 'Shelter is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Personal Finance, Budgeting, Fintech, MCP, and AI Agents.


  Shelter''s developer surface includes pricing, support, engineering blog, signup flow, and 22 more developer resources.'
plans:
- name: Shelter Plans Pricing
  plan_count: 2
  slug: shelter-money-plans-pricing
- name: Shelter Price Estimates
  plan_count: 0
  slug: shelter-money-price-estimates
random_paper: 36
rate_limits:
- limit_count: 6
  name: Shelter Rate Limits
  slug: shelter-money-rate-limits
score:
  band: developing
  composite: 40.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.89
      facet: regulatory
      mean: 15.1
      score: 34.4
      weight: 0.15
    base: 37.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.42
  coverage:
    artifact_dirs: 25
    catalog_earned: 55.0
    catalog_earned_first_party: 20.0
    catalog_gap: 60.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 78.7
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 44.2
    discoverability: 68.3
    operational_transparency: 42.9
  previous_composite: 40.4
  provenance:
    conformance: derived
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/shelter-money/shelter-money-2026-10-11T125758.png
security:
- kind: authentication
  name: Shelter Authentication
  slug: shelter-money-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Shelter Domain Security
  slug: shelter-money-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Shelter Vulnerability Disclosure
  slug: shelter-money-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Shelter Trust Center
  slug: shelter-money-trust-center
  summary_line: trust center published
slug: shelter-money
tags:
- Personal Finance
- Budgeting
- Fintech
- MCP
- AI Agents
- Cash Flow Forecasting
website: https://shelter.money
---
