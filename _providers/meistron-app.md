---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/meistron-app/llms/meistron-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/meistron-app-llms.txt
- group: agent
  href: https://artifacts.apis.io/meistron-app/mcp/meistron-app-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/meistron-app-mcp.yml
- group: agent
  href: https://artifacts.apis.io/meistron-app/well-known/meistron-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/meistron-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/meistron-app/hosts/meistron-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/meistron-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/meistron-app/vendors/meistron-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/meistron-app-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://meistron.app/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://meistron.app/legal/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://meistron.app/pricing
- group: start
  title: ''
  type: Login
  url: https://meistron.app/login
- group: auth
  href: https://artifacts.apis.io/meistron-app/security/meistron-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/meistron-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://meistron.app/
coverage:
  checked: '2026-11-18'
  detail: Provider documentation pages exist but no machine‑readable OpenAPI, AsyncAPI, GraphQL, gRPC or WSDL contracts were found.
  evidence:
  - status: 200
    url: https://meistron.app/api/mcp
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-18'
description: Meistron Handwerkersoftware provides a cloud‑based solution for German craft businesses to manage orders, planning, invoicing and time tracking. The platform offers modules for digital work‑boards, card‑payment (Tap‑to‑Pay), e‑invoicing, online appointment booking and AI‑driven assistance. It supports integration with DATEV, Lexware and other accounting tools, stores data in a German data centre and complies with GoBD and GDPR regulations. Users can test the service free for 30 days without a credit card.
image: https://meistron.app/og-image.png
layout: provider
mcp_servers:
- description: Remote MCP server at meistron.app.
  name: Meistron Handwerkersoftware MCP Server
  slug: meistron-app-mcp-yml
modified: '2026-11-18'
name: Meistron Handwerkersoftware
nav: Providers
network: true
overview: 'Meistron Handwerkersoftware is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Handwerk, Software, Software-as-a-Service, German, and Invoicing.


  Meistron Handwerkersoftware''s developer surface includes pricing and 10 more developer resources.'
random_paper: 7
score:
  band: emerging
  composite: 13.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 13.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.09
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 58.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.1
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/meistron-app/meistron-app-2026-12-08T230657.png
security:
- kind: domain-security
  name: Meistron Handwerkersoftware Domain Security
  slug: meistron-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: meistron-app
tags:
- Handwerk
- Software
- Software-as-a-Service
- German
- Invoicing
website: https://meistron.app/
---
