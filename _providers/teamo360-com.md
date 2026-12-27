---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for Teamo platform, providing client and project management functionality.
  name: Teamo API
  slug: teamo-api
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/teamo360-com/plans/teamo360-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/teamo360-com-plans-pricing.yml
- group: auth
  title: ''
  type: Compliance
  url: https://teamo360.com/security
- group: agent
  href: https://artifacts.apis.io/teamo360-com/llms/teamo360-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/teamo360-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/teamo360-com/mcp/teamo360-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/teamo360-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/teamo360-com/well-known/teamo360-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/teamo360-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/teamo360-com/hosts/teamo360-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/teamo360-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/teamo360-com/vendors/teamo360-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/teamo360-com-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://teamo360.com/security
- group: auth
  href: https://artifacts.apis.io/teamo360-com/security/teamo360-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/teamo360-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/teamo360-com/security/teamo360-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/teamo360-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://teamo360.com/
- group: docs
  title: ''
  type: Documentation
  url: https://teamo360.com/help
- group: operate
  title: ''
  type: Support
  url: https://teamo360.com/help
- group: company
  title: ''
  type: Blog
  url: https://teamo360.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://teamo360.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://teamo360.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://teamo360.com/privacy
coverage:
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL spec found on any discovered host.
  evidence:
  - status: 404
    url: https://api.teamo360.com/openapi.json
  - status: 404
    url: https://teamo360.com/api-docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-25'
description: Teamo provides client and project management software for service‑based businesses, offering modules for time‑tracking, invoicing, client portals, AI‑assisted assistance, and integrations with email, WhatsApp and LinkedIn. The platform is hosted in the EU, encrypts data at rest, and does not use client data to train AI models.
image: https://teamo360.com/og-image.png
layout: provider
mcp_servers:
- description: Remote MCP server at api.teamo360.com.
  name: Teamo MCP Server
  slug: teamo360-com-mcp-yml
modified: '2026-11-25'
name: Teamo
nav: Providers
network: true
overview: 'Teamo is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Time Tracking and Agency Software.


  Teamo''s developer surface includes documentation, support, engineering blog, pricing, and 13 more developer resources.'
plans:
- name: Teamo Plans Pricing
  plan_count: 4
  slug: teamo360-com-plans-pricing
random_paper: 11
score:
  band: emerging
  composite: 24.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.54
      facet: regulatory
      mean: 15.1
      score: 25.4
      weight: 0.15
    base: 23.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.63
  coverage:
    artifact_dirs: 11
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 58.3
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 24.6
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Teamo Domain Security
  slug: teamo360-com-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: Teamo Trust Center
  slug: teamo360-com-trust-center
  summary_line: SOC 2, ISO 27001
slug: teamo360-com
tags:
- Time Tracking
- Agency Software
website: https://teamo360.com/
---
