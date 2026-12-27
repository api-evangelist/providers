---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: true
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 13.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote Streamable HTTP MCP server, included on every plan, that lets an AI client sign in with OAuth 2.1 and ask which customers are at risk and why, read the Queue, Ledger, metrics, revenue leaks, fa
  name: North Metric MCP Server
  slug: north-metric-mcp-server
artifact_total: 6
common:
- group: operate
  href: https://artifacts.apis.io/northmetric-io/rate-limits/northmetric-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/northmetric-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/northmetric-io/plans/northmetric-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/northmetric-io-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/northmetric-io/authentication/northmetric-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/northmetric-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/northmetric-io/conformance/northmetric-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/northmetric-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/northmetric-io/llms/northmetric-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/northmetric-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/northmetric-io/mcp/northmetric-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/northmetric-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/northmetric-io/well-known/northmetric-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/northmetric-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/northmetric-io/hosts/northmetric-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/northmetric-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/northmetric-io/integrations/northmetric-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/northmetric-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/northmetric-io/vendors/northmetric-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/northmetric-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/northmetric-io/packages/northmetric-io-packages.yml
  title: ''
  type: SDKs
  url: packages/northmetric-io-packages.yml
- group: build
  href: https://artifacts.apis.io/northmetric-io/packages/northmetric-io-packages.yml
  title: ''
  type: Packages
  url: packages/northmetric-io-packages.yml
- group: auth
  title: ''
  type: Security
  url: https://www.northmetric.io/security
- group: auth
  href: https://artifacts.apis.io/northmetric-io/security/northmetric-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/northmetric-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://northmetric.io/
- group: docs
  title: ''
  type: Documentation
  url: https://www.northmetric.io/guides
- group: company
  title: ''
  type: Blog
  url: https://www.northmetric.io/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.northmetric.io/pricing
- group: start
  title: ''
  type: Login
  url: https://app.northmetric.io/login
- group: operate
  title: ''
  type: Support
  url: https://www.northmetric.io/contact
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/north-metric
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.northmetric.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.northmetric.io/privacy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.northmetric.io/privacy
- group: other
  title: ''
  type: Subprocessors
  url: https://www.northmetric.io/privacy
- group: operate
  title: ''
  type: IncidentNotification
  url: https://www.northmetric.io/privacy
- group: other
  title: ''
  type: ExitAssistance
  url: https://www.northmetric.io/security
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://app.northmetric.io/mcp
  - status: 200
    url: https://northmetric.io/
  reason: partner-login
  state: gated
created: '2026-12-25'
description: North Metric, Inc. is a New York-based company that makes churn prevention software for SaaS businesses that bill through Stripe. Connected through the North Metric Stripe App, it ranks every paying customer by money at risk, flags usage drops from Stripe Meters or PostHog, drafts retention moves (save emails, card-update notes, win-back offers, plan changes) for approval, and measures the MRR kept against a comparison group. It runs a remote MCP server, signed in with OAuth 2.1, that lets Claude, ChatGPT, Cursor and other MCP clients read churn data and act on the Queue with the user's approval; a REST API and webhooks are offered on the Enterprise plan.
image: https://www.northmetric.io/og/home.png
layout: provider
mcp_servers:
- description: Remote MCP server at app.northmetric.io over streamable HTTP requiring OAuth.
  name: North Metric MCP Server
  slug: io-northmetric-north-metric
modified: '2026-12-25'
name: North Metric
nav: Providers
network: true
overview: 'North Metric is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Churn Prevention, Customer Retention, SaaS Metrics, and Stripe.


  North Metric''s developer surface includes authentication, documentation, engineering blog, pricing, support, and 22 more developer resources.'
plans:
- name: North Metric Plans Pricing
  plan_count: 4
  slug: northmetric-io-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 1
  name: North Metric Rate Limits
  slug: northmetric-io-rate-limits
score:
  band: thin
  composite: 37.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.93
      facet: regulatory
      mean: 15.1
      score: 41.3
      weight: 0.15
    base: 33.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.26
  coverage:
    artifact_dirs: 13
    catalog_earned: 57.0
    catalog_earned_first_party: 20.0
    catalog_gap: 58.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 75.0
    operational_transparency: 33.3
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 41.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: North Metric Authentication
  slug: northmetric-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: North Metric Domain Security
  slug: northmetric-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: northmetric-io
tags:
- Company
- Churn Prevention
- Customer Retention
- SaaS Metrics
- Stripe
- Subscription
- MCP
website: https://northmetric.io/
---
