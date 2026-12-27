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
    mcp_registry_listing: listed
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
  score: 23.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Free, public Google Ads MCP server. Connect Claude, Cursor, or any MCP-compatible AI tool to your Google Ads data in under 2 minutes. Read-only, secure, unlimited usage.
  name: Google Ads MCP Server
  slug: google-ads-mcp-server
artifact_total: 6
common:
- group: commercial
  href: https://artifacts.apis.io/adramp-ai/plans/adramp-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/adramp-ai-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/adramp-ai/mcp/adramp-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/adramp-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/adramp-ai/well-known/adramp-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/adramp-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/adramp-ai/hosts/adramp-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/adramp-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/adramp-ai/vendors/adramp-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/adramp-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/adramp-ai/security/adramp-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/adramp-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://adramp.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://adramp.ai/mcp/
- group: commercial
  title: ''
  type: Pricing
  url: https://adramp.ai/pricing/
- group: company
  title: ''
  type: Blog
  url: https://adramp.ai/blog/
- group: start
  title: ''
  type: SignUp
  url: https://app.adramp.ai/accounts/signup/
- group: start
  title: ''
  type: Login
  url: https://app.adramp.ai/accounts/login/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://adramp.ai/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://adramp.ai/privacy/
- group: commercial
  href: https://artifacts.apis.io/adramp-ai/terms/adramp-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/adramp-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/adramp-ai/privacy/adramp-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/adramp-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/adramp-ai/eligibility/adramp-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/adramp-ai-eligibility.yml
coverage:
  checked: '2026-10-31'
  detail: The public MCP documentation page provides human‑readable information but no OpenAPI, AsyncAPI, GraphQL, or other machine‑readable specification is published.
  evidence:
  - status: 200
    url: https://adramp.ai/mcp/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-31'
description: AdRamp is an AI‑powered performance marketing platform that connects to Google Ads, Meta, Shopify and Klaviyo data. Users can ask natural‑language questions, get instant insights, and execute changes directly in their ad accounts via a chat interface. The tool surfaces wasteful search terms, underperforming keywords and budget drains, allowing one‑click actions such as pausing ads, adding negative keywords, and reallocating budgets. Real‑time dashboards track spend, revenue, conversions, ROAS and CPA across campaigns. AdRamp operates as a read‑only, human‑in‑the‑loop system that respects user approvals and privacy. Early‑access is free with plans to be announced.
image: https://adramp.ai/og-default.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.adramp.ai requiring OAuth.
  name: AdRamp MCP Server
  slug: adramp-ai-mcp-yml
modified: '2026-10-31'
name: AdRamp
nav: Providers
network: true
overview: 'AdRamp is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Marketing, Advertising, Analytics, and Automation.


  AdRamp''s developer surface includes pricing, engineering blog, signup flow, and 14 more developer resources.'
plans:
- name: AdRamp Plans Pricing
  plan_count: 2
  slug: adramp-ai-plans-pricing
random_paper: 36
rate_limits:
- limit_count: 0
  name: AdRamp Rate Limits
  slug: adramp-ai-rate-limits
score:
  band: emerging
  composite: 21.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 15.1
      score: 13.1
      weight: 0.15
    base: 21.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.61
  coverage:
    artifact_dirs: 25
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 68.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 21.6
  provenance:
    conformance: unknown
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/adramp-ai/adramp-ai-2026-12-08T091216.png
security:
- kind: authentication
  name: AdRamp Authentication
  slug: adramp-ai-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: AdRamp Domain Security
  slug: adramp-ai-domain-security
  summary_line: TLSv1.3 · DMARC
slug: adramp-ai
tags:
- Artificial Intelligence
- Marketing
- Advertising
- Analytics
- Automation
- Software-as-a-Service
website: https://adramp.ai/
---
