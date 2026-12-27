---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 14.6
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Remote Streamable HTTP MCP server for searching the effectsize case archive. The full endpoint (free sign-in via OAuth 2.0) returns complete case cards including how to apply, results, limitations, co
  name: effectsize MCP Server
  slug: effectsize-mcp-server
- description: Plain-URL HTTP search over the effectsize case archive for assistants that browse the web but cannot use MCP. GET https://mcp.effectsize.io/search?q={query} returns matching cases as markdown, or JSON
  name: effectsize Case Search
  slug: effectsize-case-search
artifact_total: 8
common:
- group: commercial
  title: ''
  type: Pricing
  url: https://effectsize.io/cases/pricing-in-yandex-lavka/
- group: operate
  href: https://artifacts.apis.io/effectsize-io/rate-limits/effectsize-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/effectsize-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/effectsize-io/plans/effectsize-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/effectsize-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/effectsize-io/conventions/effectsize-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/effectsize-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/effectsize-io/authentication/effectsize-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/effectsize-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/effectsize-io/scopes/effectsize-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/effectsize-io-scopes.yml
- group: agent
  href: https://artifacts.apis.io/effectsize-io/llms/effectsize-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/effectsize-io-llms.txt
- group: build
  href: https://artifacts.apis.io/effectsize-io/mcp/effectsize-io-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/effectsize-io-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/effectsize-io/mcp/effectsize-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/effectsize-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/effectsize-io/well-known/effectsize-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/effectsize-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/effectsize-io/hosts/effectsize-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/effectsize-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/effectsize-io/integrations/effectsize-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/effectsize-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/effectsize-io/vendors/effectsize-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/effectsize-io-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://effectsize.io/
- group: auth
  href: https://artifacts.apis.io/effectsize-io/security/effectsize-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/effectsize-io-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://effectsize.io/mcp/
- group: company
  title: ''
  type: About
  url: https://effectsize.io/about/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://effectsize.io/privacy/
- group: start
  title: ''
  type: Login
  url: https://effectsize.io/auth/login?return=/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://effectsize.io/privacy/
- group: other
  title: ''
  type: DataResidency
  url: https://effectsize.io/privacy/
- group: other
  title: ''
  type: AITransparency
  url: https://effectsize.io/about/
created: '2026-12-24'
description: effectsize (effectsize.io) is a curated library of applied product analytics and machine learning case studies drawn from company engineering blogs, papers, slide decks and conference talks, many not in English, each digested into a short English card covering the problem, method, evidence, results and limitations with a link to the original. It exposes the archive to AI agents through a remote MCP server (a public no-sign-in endpoint and a full endpoint behind free OAuth sign-in), a plain-URL search endpoint returning markdown or JSON, markdown twins of every case page and an llms.txt index.
image: https://effectsize.io/a/og.ce15d77551.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.effectsize.io over streamable HTTP requiring OAuth; 2 tools listed.
  name: effectsize MCP Server
  slug: effectsize-cases
modified: '2026-12-25'
name: effectsize
nav: Providers
network: true
overview: 'effectsize is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Product Analytics, Machine Learning, A/B Testing, and Causal Inference.


  effectsize''s developer surface includes pricing, authentication, documentation, and 19 more developer resources.'
plans:
- name: effectsize Plans Pricing
  plan_count: 1
  slug: effectsize-io-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 1
  name: effectsize Rate Limits
  slug: effectsize-io-rate-limits
scopes:
- name: effectsize Scopes
  scope_count: 4
  slug: effectsize-io-scopes
  summary_line: 4 scopes
score:
  band: emerging
  composite: 25.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.03
      facet: regulatory
      mean: 15.1
      score: 28.6
      weight: 0.15
    base: 23.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.12
  coverage:
    artifact_dirs: 13
    catalog_earned: 53.0
    catalog_earned_first_party: 16.0
    catalog_gap: 62.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 44.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 75.0
    operational_transparency: 19.0
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: effectsize Authentication
  slug: effectsize-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: effectsize Domain Security
  slug: effectsize-io-domain-security
  summary_line: TLSv1.3 · HSTS
slug: effectsize-io
tags:
- Company
- Product Analytics
- Machine Learning
- A/B Testing
- Causal Inference
- Case Studies
- MCP
- Data Science
website: https://effectsize.io/
---
