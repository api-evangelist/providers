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
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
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
    mcp_server: verified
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
  score: 13.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: PowMCP provides a suite of web-based developer utilities accessible via its web interface.
  name: PowMCP Developer Tools
  slug: powmcp-developer-tools
artifact_total: 6
common:
- group: agent
  href: https://artifacts.apis.io/powmcp-com/mcp/powmcp-com-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/powmcp-com-hosted-mcp.yml
- group: operate
  href: https://artifacts.apis.io/powmcp-com/rate-limits/powmcp-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/powmcp-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/powmcp-com/plans/powmcp-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/powmcp-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/powmcp-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/powmcp-com/authentication/powmcp-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/powmcp-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/powmcp-com/scopes/powmcp-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/powmcp-com-scopes.yml
- group: agent
  href: https://artifacts.apis.io/powmcp-com/llms/powmcp-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/powmcp-com-llms.txt
- group: other
  href: https://artifacts.apis.io/powmcp-com/hosts/powmcp-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/powmcp-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/powmcp-com/vendors/powmcp-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/powmcp-com-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://powmcp.com/apps/categories/security/
- group: company
  title: ''
  type: Newsroom
  url: https://powmcp.com/apps/categories/media/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://powmcp.com/apps/categories/developer/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/powmcp
- group: auth
  href: https://artifacts.apis.io/powmcp-com/security/powmcp-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/powmcp-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://powmcp.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://powmcp.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://powmcp.com/privacy
- group: commercial
  href: https://artifacts.apis.io/powmcp-com/terms/powmcp-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/powmcp-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/powmcp-com/privacy/powmcp-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/powmcp-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/powmcp-com/eligibility/powmcp-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/powmcp-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/powmcp-com/ai-preferences/powmcp-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/powmcp-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/powmcp-com/data-license/powmcp-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/powmcp-com-data-license.yml
coverage:
  checked: '2026-10-29'
  detail: Developer portal provides web tools but no machine‑readable API specification.
  evidence:
  - status: 200
    url: https://powmcp.com/apps/categories/developer/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-29'
description: PowMCP offers a suite of single‑job utility applications designed to work with AI assistants such as ChatGPT, Claude, and MCP agents. These tools enable users to perform tasks like website checking, file validation, and other lightweight operations directly in the browser or through AI integrations. All apps are provided free of charge and aim to extend the capabilities of conversational AI platforms.
image: https://powmcp.com/images/logo/favicon/favicon-256.png
layout: provider
modified: '2026-10-29'
name: powmcp-com
nav: Providers
network: true
overview: 'powmcp-com is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Utilities, ChatGPT, Claude, and MCP.


  powmcp-com''s developer surface includes authentication and 21 more developer resources.'
plans:
- name: powmcp-com Plans Pricing
  plan_count: 3
  slug: powmcp-com-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 2
  name: powmcp-com Rate Limits
  slug: powmcp-com-rate-limits
scopes:
- name: powmcp-com Scopes
  scope_count: 2
  slug: powmcp-com-scopes
  summary_line: 2 scopes
score:
  band: thin
  composite: 29.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.73
      facet: regulatory
      mean: 13.2
      score: 24.7
      weight: 0.15
    base: 28.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.8
  coverage:
    artifact_dirs: 30
    catalog_earned: 52.0
    catalog_earned_first_party: 20.0
    catalog_gap: 63.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.2
    discoverability: 68.3
    operational_transparency: 33.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 29.8
  provenance:
    conformance: unknown
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 24.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/powmcp-com/powmcp-com-2026-11-03T141430.png
security:
- kind: authentication
  name: powmcp-com Authentication
  slug: powmcp-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: powmcp-com Domain Security
  slug: powmcp-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: powmcp-com
tags:
- Artificial Intelligence
- Utilities
- ChatGPT
- Claude
- MCP
website: https://powmcp.com/
---
