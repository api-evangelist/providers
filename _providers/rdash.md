---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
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
    mcp_server: platform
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
  score: 22.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Read-only, OAuth-protected MCP integration that lets RDash customers connect their RDash account to ChatGPT or Claude and ask questions about project data such as BOQs, orders, invoices, schedules, pr
  name: RDash AI Integration (MCP)
  slug: rdash-ai-integration-mcp
artifact_total: 7
common:
- group: auth
  href: https://artifacts.apis.io/rdash/scopes/rdash-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/rdash-scopes.yml
- group: agent
  href: https://artifacts.apis.io/rdash/mcp/rdash-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/rdash-mcp.yml
- group: commercial
  href: https://artifacts.apis.io/rdash/plans/rdash-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/rdash-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/rdash/authentication/rdash-authentication.yml
  title: ''
  type: Authentication
  url: authentication/rdash-authentication.yml
- group: agent
  href: https://artifacts.apis.io/rdash/llms/rdash-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rdash-llms.txt
- group: agent
  href: https://artifacts.apis.io/rdash/well-known/rdash-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/rdash-well-known.yml
- group: other
  href: https://artifacts.apis.io/rdash/hosts/rdash-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/rdash-hosts.yml
- group: build
  href: https://artifacts.apis.io/rdash/integrations/rdash-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/rdash-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/rdash/vendors/rdash-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/rdash-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://rdash.ai/
- group: auth
  href: https://artifacts.apis.io/rdash/security/rdash-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rdash-domain-security.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://rdash.ai/pricing/
- group: company
  title: ''
  type: Blog
  url: https://rdash.ai/blog/
- group: operate
  title: ''
  type: Support
  url: https://help.rdash.io/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://rdash.ai/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://rdash.ai/privacy-policy/
created: '2026-12-23'
description: RDash (Vonken Brandtech Private Limited, Gurugram, India; Y Combinator W22) is an AI-native construction management platform that unifies design, procurement, finance and site teams for construction companies, interior fit-out firms, developers and design studios. It covers BOQ and change orders, schedules, design approvals, vendor orders and invoices, daily progress reports, snags and site surveys, with web, Android and iOS apps and ERP/accounting integrations. RDash publishes no public REST API; its privacy policy documents a read-only, OAuth-connected AI integration server that customers connect from ChatGPT or Claude.
image: https://rdash.ai/wp-content/uploads/2024/04/og.jpg
layout: provider
mcp_servers:
- description: 'RDash''s privacy policy documents a hosted "RDash AI integration server" that lets a customer connect their RDash account to a third-party AI assistant (ChatGPT or Claude) to ask questions about RDash '
  name: RDash AI Integrations (ChatGPT and Claude)
  slug: rdash-ai-integration-server
modified: '2026-12-23'
name: RDash
nav: Providers
network: true
overview: 'RDash is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Construction, Construction Management, Project Management, and Procurement.


  RDash''s developer surface includes authentication, pricing, engineering blog, support, and 12 more developer resources.'
plans:
- name: RDash Plans Pricing
  plan_count: 2
  slug: rdash-plans-pricing
random_paper: 10
rate_limits:
- limit_count: 0
  name: RDash Rate Limits
  slug: rdash-rate-limits
scopes:
- name: RDash Scopes
  scope_count: 5
  slug: rdash-scopes
  summary_line: 5 scopes
score:
  band: emerging
  composite: 22.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.28
      facet: regulatory
      mean: 15.1
      score: 23.6
      weight: 0.15
    base: 21.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.88
  coverage:
    artifact_dirs: 12
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 75.0
    operational_transparency: 0.0
  provenance:
    mcp: site-plugin
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: RDash Authentication
  slug: rdash-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: RDash Domain Security
  slug: rdash-domain-security
  summary_line: DMARC
slug: rdash
tags:
- Company
- Construction
- Construction Management
- Project Management
- Procurement
- Software-as-a-Service
- B2B
- MCP
website: https://rdash.ai/
---
