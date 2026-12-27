---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: flavored
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 10.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Rundoo's remote Model Context Protocol server (Streamable HTTP, no authentication). Read-only tools search, list and read rundoo.ai pages as markdown; two write tools submit a demo request or a retail
  name: Rundoo MCP Server
  slug: rundoo-mcp-server
artifact_total: 5
common:
- group: start
  title: ''
  type: GettingStarted
  url: https://rundoo.ai/insights/garden-center-plant-product-setup/
- group: agent
  href: https://artifacts.apis.io/rundoo/llms/rundoo-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rundoo-llms.txt
- group: other
  href: https://artifacts.apis.io/rundoo/a2a/rundoo-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/rundoo-a2a.yml
- group: agent
  href: https://artifacts.apis.io/rundoo/mcp/rundoo-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/rundoo-mcp.yml
- group: agent
  href: https://artifacts.apis.io/rundoo/well-known/rundoo-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/rundoo-well-known.yml
- group: other
  href: https://artifacts.apis.io/rundoo/hosts/rundoo-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/rundoo-hosts.yml
- group: build
  href: https://artifacts.apis.io/rundoo/integrations/rundoo-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/rundoo-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/rundoo/vendors/rundoo-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/rundoo-vendors.yml
- group: auth
  href: https://artifacts.apis.io/rundoo/security/rundoo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rundoo-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://rundoo.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://rundoo.ai/resources/guides/
- group: operate
  title: ''
  type: HelpCenter
  url: https://rundocs.com/
- group: operate
  title: ''
  type: Support
  url: https://rundoo.ai/support/
- group: commercial
  title: ''
  type: Pricing
  url: https://rundoo.ai/pricing/
- group: start
  title: ''
  type: SignUp
  url: https://rundoo.ai/signup/
- group: company
  title: ''
  type: Newsroom
  url: https://rundoo.ai/press/
- group: company
  title: ''
  type: Partners
  url: https://rundoo.ai/partners/
- group: operate
  title: ''
  type: FAQ
  url: https://rundoo.ai/faq/
- group: company
  title: ''
  type: About
  url: https://rundoo.ai/about/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/rundoo
- group: commercial
  title: ''
  type: TermsOfService
  url: https://rundoo.ai/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://rundoo.ai/privacy/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://rundoo.ai/privacy/
created: '2026-12-23'
description: Rundoo is an AI-first point of sale and ERP for independent supply stores (hardware, paint, lumber and building materials, farm and feed, garden centers and landscape supply), combining POS, inventory, purchasing, pricing, Stripe-integrated payments, accounts receivable, e-commerce and the general ledger with Dooey, an AI agent that works on the store's own data. Founded in 2021 with offices in San Mateo and Chicago. Rundoo publishes no public product API; its agent surface is a no-auth remote MCP server, an A2A agent card, an MCP server card, llms.txt and markdown mirrors of every page on rundoo.ai.
image: https://pub-5247264bd04e4ebeaecbbedb3bebb9f8.r2.dev/static/images/og/home-2ead07fb.jpg
layout: provider
mcp_servers:
- description: 'Rundoo''s own remote MCP server over Streamable HTTP, advertised in https://rundoo.ai/llms.txt, the A2A agent card and the MCP server card. Three read-only tools search and read rundoo.ai as markdown; '
  name: Rundoo MCP Server
  slug: rundoo
modified: '2026-12-23'
name: Rundoo
nav: Providers
network: true
overview: 'Rundoo is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Point-of-Sale, ERP, Retail, and Hardware Stores.


  Rundoo''s developer surface includes getting-started guide, documentation, support, pricing, signup flow, FAQ, and 17 more developer resources.'
plans:
- name: Rundoo Plans Pricing
  plan_count: 0
  slug: rundoo-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 0
  name: Rundoo Rate Limits
  slug: rundoo-rate-limits
score:
  band: emerging
  composite: 19.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.21
      facet: regulatory
      mean: 19.5
      score: 11.4
      weight: 0.15
    base: 20.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.44
  coverage:
    artifact_dirs: 11
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 36.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 76.7
    operational_transparency: 4.8
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 11.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Rundoo Domain Security
  slug: rundoo-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: rundoo
tags:
- Company
- Point-of-Sale
- ERP
- Retail
- Hardware Stores
- Inventory
- Payments
- Artificial Intelligence
- MCP
website: https://rundoo.ai/
---
