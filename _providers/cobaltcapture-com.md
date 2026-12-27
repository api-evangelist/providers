---
access_model:
  confidence: high
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 9.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote MCP server (Streamable HTTP) through which Claude, ChatGPT, Cursor, VS Code, Claude Code and Codex run Cobalt Capture studies (pricing teardown, website teardown, comparison study, usability pa
  name: Cobalt Capture MCP Server
  slug: cobalt-capture-mcp-server
artifact_total: 6
common:
- group: build
  href: https://artifacts.apis.io/cobaltcapture-com/integrations/cobaltcapture-com-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/cobaltcapture-com-integration-edges.yml
- group: operate
  href: https://artifacts.apis.io/cobaltcapture-com/rate-limits/cobaltcapture-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cobaltcapture-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/cobaltcapture-com/plans/cobaltcapture-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cobaltcapture-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/cobaltcapture-com/conventions/cobaltcapture-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/cobaltcapture-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/cobaltcapture-com/authentication/cobaltcapture-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cobaltcapture-com-authentication.yml
- group: operate
  href: https://artifacts.apis.io/cobaltcapture-com/lifecycle/cobaltcapture-com-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/cobaltcapture-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/cobaltcapture-com/lifecycle/cobaltcapture-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/cobaltcapture-com-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/cobaltcapture-com/llms/cobaltcapture-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cobaltcapture-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/cobaltcapture-com/mcp/cobaltcapture-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/cobaltcapture-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/cobaltcapture-com/hosts/cobaltcapture-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cobaltcapture-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/cobaltcapture-com/vendors/cobaltcapture-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cobaltcapture-com-vendors.yml
- group: docs
  title: ''
  type: APIReference
  url: https://cobaltcapture.com/reference/
- group: auth
  href: https://artifacts.apis.io/cobaltcapture-com/security/cobaltcapture-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cobaltcapture-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cobaltcapture.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://cobaltcapture.com/developers
- group: docs
  title: ''
  type: Documentation
  url: https://cobaltcapture.com/guides/
- group: company
  title: ''
  type: Blog
  url: https://cobaltcapture.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://cobaltcapture.com/pricing
- group: operate
  title: ''
  type: Support
  url: https://cobaltcapture.com/contact
- group: operate
  title: ''
  type: FAQ
  url: https://cobaltcapture.com/faq/
- group: company
  title: ''
  type: About
  url: https://cobaltcapture.com/about
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cobaltcapture.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cobaltcapture.com/privacy
- group: commercial
  href: https://artifacts.apis.io/cobaltcapture-com/terms/cobaltcapture-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cobaltcapture-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cobaltcapture-com/privacy/cobaltcapture-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cobaltcapture-com-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/cobaltcapture-com/data-license/cobaltcapture-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cobaltcapture-com-data-license.yml
created: '2026-11-04'
description: 'Cobalt Capture (cobaltcapture.com) is an AI-driven visual feedback service: you give an AI assistant a URL and it runs a ready-made study (pricing page teardown, website teardown, product comparison, first-time-user usability pass) and returns a shareable review with real screenshots, ranked problems and a verdict on top, plus a markdown version a coding agent can read. It connects to Claude, ChatGPT, Cursor, VS Code, Claude Code and Codex through the Cobalt MCP server at https://cobaltcapture.com/mcp. Originally surfaced via the MCP registry harvest.'
image: https://cobaltcapture.com/static/og/default.png?v=35a2ab32
layout: provider
mcp_servers:
- description: Annotated-screenshot reviews and ready-made product studies your AI agent can read, run, and share. Read a review as notes plus each annotated screenshot as an image; run a maintained study (pricing t
  name: Cobalt Capture MCP Server
  slug: cobalt-capture
modified: '2026-11-04'
name: Cobalt Capture
nav: Providers
network: true
overview: 'Cobalt Capture is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Visual Feedback, Screenshots, Usability Testing, and Website Review.


  Cobalt Capture''s developer surface includes authentication, API reference, documentation, engineering blog, pricing, support, FAQ, and 19 more developer resources.'
plans:
- name: Cobalt Capture Plans Pricing
  plan_count: 2
  slug: cobaltcapture-com-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 2
  name: Cobalt Capture Rate Limits
  slug: cobaltcapture-com-rate-limits
score:
  band: thin
  composite: 30.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 15.1
      score: 16.3
      weight: 0.15
    base: 30.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.57
  coverage:
    artifact_dirs: 19
    catalog_earned: 53.0
    catalog_earned_first_party: 16.0
    catalog_gap: 62.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 44.2
    discoverability: 75.0
    operational_transparency: 26.2
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 30.6
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Cobalt Capture Authentication
  slug: cobaltcapture-com-authentication
  summary_line: 4 schemes
- kind: domain-security
  name: Cobalt Capture Domain Security
  slug: cobaltcapture-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: cobaltcapture-com
tags:
- Company
- Visual Feedback
- Screenshots
- Usability Testing
- Website Review
- AI Agents
- MCP
- Pricing Teardown
website: https://cobaltcapture.com/
---
