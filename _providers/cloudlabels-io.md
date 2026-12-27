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
- description: Hosted Model Context Protocol server that lets an AI assistant (ChatGPT, Grok, Claude, Cursor) work in a Cloudlabels workspace - search, add and bulk-update items, plan spreadsheet/CSV imports, design
  name: Cloudlabels MCP Server
  slug: cloudlabels-mcp
artifact_total: 8
common:
- group: commercial
  href: https://artifacts.apis.io/cloudlabels-io/plans/cloudlabels-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cloudlabels-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/cloudlabels-io/conventions/cloudlabels-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/cloudlabels-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/cloudlabels-io/authentication/cloudlabels-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/cloudlabels-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/cloudlabels-io/scopes/cloudlabels-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/cloudlabels-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/cloudlabels-io/lifecycle/cloudlabels-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/cloudlabels-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/cloudlabels-io/conformance/cloudlabels-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cloudlabels-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/cloudlabels-io/llms/cloudlabels-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cloudlabels-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/cloudlabels-io/well-known/cloudlabels-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cloudlabels-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/cloudlabels-io/hosts/cloudlabels-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/cloudlabels-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/cloudlabels-io/integrations/cloudlabels-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/cloudlabels-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/cloudlabels-io/vendors/cloudlabels-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/cloudlabels-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/cloudlabels-io/security/cloudlabels-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cloudlabels-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.cloudlabels.io/
- group: docs
  title: ''
  type: Documentation
  url: https://www.cloudlabels.io/guides/
- group: agent
  title: ''
  type: MCPServer
  url: https://www.cloudlabels.io/mcp/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.cloudlabels.io/pricing/
- group: operate
  title: ''
  type: Support
  url: https://www.cloudlabels.io/contact/
- group: operate
  title: ''
  type: FAQ
  url: https://www.cloudlabels.io/faq/
- group: company
  title: ''
  type: About
  url: https://www.cloudlabels.io/about/
- group: start
  title: ''
  type: Login
  url: https://app.cloudlabels.io/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.cloudlabels.io/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cloudlabels.io/privacy/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@cloudlabels-app
- group: other
  title: ''
  type: X
  url: https://x.com/CloudLabelsApp
coverage:
  checked: '2026-12-24'
  detail: Cloudlabels' only API surface is the hosted MCP server at api.cloudlabels.io/mcp, documented in prose on www.cloudlabels.io/mcp/ and llms.txt; it answers 401 without OAuth/API-key credentials, and no OpenAPI, AsyncAPI, GraphQL or published tool schema exists on any of its hosts.
  evidence:
  - status: 200
    url: https://www.cloudlabels.io/mcp/
  - status: 200
    url: https://www.cloudlabels.io/llms.txt
  - status: 401
    url: https://api.cloudlabels.io/mcp
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-24'
description: Cloudlabels is browser-based label and barcode software from Norway, developed and operated by Furø Tech ENK (founder Michael Furø). It lets businesses design and print product labels, hang tags, garment, shipping, inventory and pallet labels with EAN-13, Code 128, GS1, DataMatrix and QR codes, importing products from Excel or CSV and printing to Avery and HERMA sheets. It also offers an iOS app in beta for scanning and stock counting, and a hosted MCP server at api.cloudlabels.io/mcp that lets AI assistants search items, import spreadsheets, manage stock and orders, design label templates and print, authenticated via OAuth or a scoped API key.
image: https://www.cloudlabels.io/logo-black-304.png
layout: provider
mcp_servers:
- description: ''
  name: Cloudlabels MCP Server
  slug: https-www-cloudlabels-io-mcp
- description: Remote MCP server at api.cloudlabels.io over streamable HTTP requiring OAuth.
  name: Cloudlabels MCP
  slug: cloudlabels-mcp
modified: '2026-12-24'
name: Cloudlabels
nav: Providers
network: true
overview: 'Cloudlabels is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Labels, Barcodes, Label Printing, and QR Codes.


  Cloudlabels'' developer surface includes authentication, documentation, pricing, support, FAQ, YouTube channel, and 18 more developer resources.'
plans:
- name: Cloudlabels Plans Pricing
  plan_count: 4
  slug: cloudlabels-io-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 0
  name: Cloudlabels Rate Limits
  slug: cloudlabels-io-rate-limits
scopes:
- name: Cloudlabels Scopes
  scope_count: 7
  slug: cloudlabels-io-scopes
  summary_line: 7 scopes
score:
  band: thin
  composite: 29.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.43
      facet: regulatory
      mean: 15.1
      score: 31.3
      weight: 0.15
    base: 27.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.57
  coverage:
    artifact_dirs: 16
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 31.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Cloudlabels Authentication
  slug: cloudlabels-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Cloudlabels Domain Security
  slug: cloudlabels-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: cloudlabels-io
tags:
- Company
- Labels
- Barcodes
- Label Printing
- QR Codes
- Inventory
- MCP
website: https://www.cloudlabels.io/
---
