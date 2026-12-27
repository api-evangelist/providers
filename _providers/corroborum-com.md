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
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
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
  score: 17.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote MCP server (Streamable HTTP, OAuth 2.1 sign-in via WorkOS AuthKit) that gives AI assistants such as Claude, ChatGPT and Copilot scholarly literature search over 220M+ OpenAlex papers through tw
  name: Corroborum MCP Server
  slug: corroborum-mcp-server
artifact_total: 7
common:
- group: operate
  href: https://artifacts.apis.io/corroborum-com/rate-limits/corroborum-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/corroborum-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/corroborum-com/plans/corroborum-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/corroborum-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/corroborum-com/conventions/corroborum-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/corroborum-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/corroborum-com/authentication/corroborum-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/corroborum-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/corroborum-com/scopes/corroborum-com-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/corroborum-com-scopes.yml
- group: design
  href: https://artifacts.apis.io/corroborum-com/errors/corroborum-com-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/corroborum-com-error-codes.yml
- group: design
  href: https://artifacts.apis.io/corroborum-com/conformance/corroborum-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/corroborum-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/corroborum-com/llms/corroborum-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/corroborum-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/corroborum-com/mcp/corroborum-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/corroborum-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/corroborum-com/hosts/corroborum-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/corroborum-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/corroborum-com/integrations/corroborum-com-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/corroborum-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/corroborum-com/vendors/corroborum-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/corroborum-com-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://corroborum.com/
- group: docs
  title: ''
  type: Documentation
  url: https://corroborum.com/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://corroborum.com/docs/connect
- group: commercial
  title: ''
  type: Pricing
  url: https://corroborum.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://corroborum.com/sign-up
- group: start
  title: ''
  type: Login
  url: https://corroborum.com/sign-in
- group: commercial
  title: ''
  type: TermsOfService
  url: https://corroborum.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://corroborum.com/privacy
- group: operate
  title: ''
  type: Support
  url: mailto:support@corroborum.com
- group: auth
  href: https://artifacts.apis.io/corroborum-com/security/corroborum-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/corroborum-com-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/corroborum-com/terms/corroborum-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/corroborum-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/corroborum-com/privacy/corroborum-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/corroborum-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/corroborum-com/eligibility/corroborum-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/corroborum-com-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/corroborum-com/data-license/corroborum-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/corroborum-com-data-license.yml
created: '2026-11-04'
description: Corroborum is a literature search connector for AI assistants (Claude, ChatGPT, Copilot), operated by Founderproof, Inc., a Delaware corporation. It lets an assistant search 220M+ scholarly papers from every field, ranked for relevance, returning abstracts and source links, flagging retracted work using OpenAlex retraction data, and expanding results through citations. It is delivered as an MCP connector with tools such as search_papers, with a free tier of 25 searches a month and paid Pro and Max plans.
image: https://corroborum.com/apple-icon.png
layout: provider
mcp_servers:
- description: Remote MCP server giving AI assistants (Claude, ChatGPT, Copilot) scholarly literature search over 220M+ OpenAlex papers, ranked for relevance, flagged for retractions, and expandable through citation
  name: Corroborum MCP Server
  slug: corroborum
modified: '2026-11-04'
name: Corroborum
nav: Providers
network: true
overview: 'Corroborum is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Academic Research, Literature Search, Scholarly Papers, and MCP.


  Corroborum''s developer surface includes authentication, documentation, getting-started guide, pricing, signup flow, support, and 20 more developer resources.'
plans:
- name: Corroborum Plans Pricing
  plan_count: 3
  slug: corroborum-com-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 12
  name: Corroborum Rate Limits
  slug: corroborum-com-rate-limits
scopes:
- name: Corroborum Scopes
  scope_count: 4
  slug: corroborum-com-scopes
  summary_line: 4 scopes
score:
  band: thin
  composite: 37.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.44
      facet: regulatory
      mean: 18.4
      score: 28.0
      weight: 0.15
    base: 35.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.18
  coverage:
    artifact_dirs: 21
    catalog_earned: 61.0
    catalog_earned_first_party: 24.0
    catalog_gap: 54.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 37.2
    discoverability: 75.0
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 37.2
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 28.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Corroborum Authentication
  slug: corroborum-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Corroborum Domain Security
  slug: corroborum-com-domain-security
  summary_line: TLSv1.3
slug: corroborum-com
tags:
- Company
- Academic Research
- Literature Search
- Scholarly Papers
- MCP
- AI Assistant
- Citations
website: https://corroborum.com/
---
