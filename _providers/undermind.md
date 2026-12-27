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
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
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
  score: 24.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'Hosted remote MCP server (Streamable HTTP) exposing Undermind''s literature research toolkit to agents: launch deep literature searches, search papers, authors and clinical trials, read full-text PDFs '
  name: Undermind MCP Server
  slug: undermind-mcp-server
artifact_total: 7
common:
- group: operate
  href: https://artifacts.apis.io/undermind/rate-limits/undermind-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/undermind-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/undermind/plans/undermind-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/undermind-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/undermind/conventions/undermind-conventions.yml
  title: ''
  type: Conventions
  url: conventions/undermind-conventions.yml
- group: auth
  href: https://artifacts.apis.io/undermind/authentication/undermind-authentication.yml
  title: ''
  type: Authentication
  url: authentication/undermind-authentication.yml
- group: agent
  href: https://artifacts.apis.io/undermind/well-known/undermind-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/undermind-well-known.yml
- group: other
  href: https://artifacts.apis.io/undermind/hosts/undermind-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/undermind-hosts.yml
- group: build
  href: https://artifacts.apis.io/undermind/integrations/undermind-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/undermind-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/undermind/vendors/undermind-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/undermind-vendors.yml
- group: auth
  href: https://artifacts.apis.io/undermind/security/undermind-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/undermind-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.undermind.ai
- group: docs
  title: ''
  type: Documentation
  url: https://www.undermind.ai/mcp
- group: docs
  title: ''
  type: APIReference
  url: https://www.undermind.ai/mcp/reference
- group: commercial
  title: ''
  type: Pricing
  url: https://www.undermind.ai/#pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.undermind.ai/signup
- group: start
  title: ''
  type: Login
  url: https://app.undermind.ai/login
- group: company
  title: ''
  type: Blog
  url: https://www.undermind.ai/blog/genesis-mission
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.undermind.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.undermind.ai/privacy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/undermind-ai
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.undermind.ai/privacy
created: '2026-12-24'
description: 'Undermind (Undermind AI, Inc., a Y Combinator company) builds an AI co-researcher for the scientific literature: deep literature search over hundreds of millions of papers, full-text and figure reading, cited report writing, and persistent research workspaces used by industry R&D teams, academic labs and U.S. Department of Energy national labs. Its developer surface is a hosted remote MCP server (Streamable HTTP, user-scoped OAuth 2.0 with PKCE) that lets ChatGPT, Claude, Cursor, Copilot and custom agent platforms run Undermind''s research tools.'
image: https://www.undermind.ai/share-card.png
layout: provider
mcp_servers:
- description: 'Undermind''s hosted remote MCP server exposing its scientific-literature research toolkit (deep search, full-text reading, report writing, workspace memory and organization) to agents. User-scoped: eve'
  name: Undermind MCP
  slug: undermind-mcp
modified: '2026-12-24'
name: Undermind
nav: Providers
network: true
overview: 'Undermind is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Scientific Literature, Research, and Academic Search.


  Undermind''s developer surface includes authentication, documentation, API reference, pricing, signup flow, engineering blog, and 14 more developer resources.'
plans:
- name: Undermind Plans Pricing
  plan_count: 4
  slug: undermind-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 3
  name: Undermind Rate Limits
  slug: undermind-rate-limits
scopes:
- name: Undermind Scopes
  scope_count: 1
  slug: undermind-scopes
  summary_line: 1 scope
score:
  band: thin
  composite: 30.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.53
      facet: regulatory
      mean: 12.1
      score: 22.3
      weight: 0.15
    base: 28.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.46
  coverage:
    artifact_dirs: 12
    catalog_earned: 61.0
    catalog_earned_first_party: 24.0
    catalog_gap: 54.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 30.2
    discoverability: 68.3
    operational_transparency: 28.6
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 22.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Undermind Authentication
  slug: undermind-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Undermind Domain Security
  slug: undermind-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: undermind
tags:
- Company
- Artificial Intelligence
- Scientific Literature
- Research
- Academic Search
- MCP
- Agent-Native
- Life Sciences
website: https://www.undermind.ai
---
