---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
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
  score: 11.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote Model Context Protocol endpoint advertised by Drillbit's own OAuth protected-resource metadata (https://drillbit.ai/.well-known/oauth-protected-resource names resource https://drillbit.ai/api/m
  name: Drillbit MCP Server
  slug: drillbit-mcp-server
artifact_total: 6
common:
- group: build
  href: https://artifacts.apis.io/drillbit/integrations/drillbit-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/drillbit-integration-edges.yml
- group: auth
  href: https://artifacts.apis.io/drillbit/authentication/drillbit-authentication.yml
  title: ''
  type: Authentication
  url: authentication/drillbit-authentication.yml
- group: agent
  href: https://artifacts.apis.io/drillbit/well-known/drillbit-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/drillbit-well-known.yml
- group: other
  href: https://artifacts.apis.io/drillbit/hosts/drillbit-hosts.yml
  title: ''
  type: Hosts
  url: hosts/drillbit-hosts.yml
- group: other
  href: https://artifacts.apis.io/drillbit/vendors/drillbit-vendors.yml
  title: ''
  type: Vendors
  url: vendors/drillbit-vendors.yml
- group: auth
  href: https://artifacts.apis.io/drillbit/security/drillbit-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/drillbit-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.drillbit.ai/
- group: start
  title: ''
  type: Login
  url: https://app.drillbit.com/
- group: operate
  title: ''
  type: Support
  url: https://www.drillbit.ai/contact#support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.drillbit.ai/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.drillbit.ai/privacy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/98805941
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/drillbit.ai/
- group: company
  title: ''
  type: Careers
  url: https://www.ycombinator.com/companies/drillbit/jobs
coverage:
  checked: '2026-12-15'
  detail: Drillbit's well-known protected-resource metadata advertises an MCP server at drillbit.ai/api/mcp (and app.drillbit.ai/api/mcp) that answers anonymous initialize/tools/list with 401 invalid_token, every other path on drillbit.ai and app.drillbit.ai (openapi.json, docs, llms.txt) returns 401 "Sign in to continue", and the marketing site publishes no API docs, tool list or contract.
  evidence:
  - status: 200
    url: https://drillbit.ai/.well-known/oauth-protected-resource
  - status: 401
    url: https://drillbit.ai/api/mcp
  - status: 401
    url: https://app.drillbit.ai/api/mcp
  - status: 401
    url: https://drillbit.ai/openapi.json
  - status: 401
    url: https://app.drillbit.ai/openapi.json
  reason: auth-required
  state: gated
created: '2026-12-15'
description: Drillbit, Inc. (Y Combinator Summer 2024, Austin, Texas) builds AI employees for residential contractors and home service businesses. Its AI employee, Mason, handles lead generation, AI reception, LLM-based quoting, scheduling, dispatch and collections on top of Drillbit's own CRM, tracing paid jobs back to the marketing channels that won them, while the contractor's team runs the appointments. No public developer API, documentation or developer portal is published on drillbit.ai; the web app at app.drillbit.com is a customer sign-in.
image: https://drillbit.ai/drillbit-brand/share-v1.png
layout: provider
mcp_servers:
- description: ''
  name: Drillbit MCP Server
  slug: mcp
modified: '2026-12-15'
name: Drillbit
nav: Providers
network: true
overview: 'Drillbit is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, AI Agents, Home Services, and Contractors.


  Drillbit''s developer surface includes authentication, support, and 12 more developer resources.'
plans:
- name: Drillbit Plans Pricing
  plan_count: 0
  slug: drillbit-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 0
  name: Drillbit Rate Limits
  slug: drillbit-rate-limits
score:
  band: emerging
  composite: 15.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.06
      facet: regulatory
      mean: 15.1
      score: 14.7
      weight: 0.15
    base: 15.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.57
  coverage:
    artifact_dirs: 11
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.3
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 68.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.3
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Drillbit Authentication
  slug: drillbit-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Drillbit Domain Security
  slug: drillbit-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: drillbit
tags:
- Company
- Artificial Intelligence
- AI Agents
- Home Services
- Contractors
- CRM
- Scheduling
- Dispatch
- Lead Generation
website: https://www.drillbit.ai/
---
