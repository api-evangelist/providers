---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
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
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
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
  score: 5.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote MCP server built and operated by Amari that connects AI tools such as ChatGPT and Claude to an organization's CargoWise data through eAdaptor, answering questions about individual shipments (st
  name: Amari MCP Server
  slug: amari-mcp-server
artifact_total: 6
common:
- group: design
  href: https://artifacts.apis.io/amari/conventions/amari-conventions.yml
  title: ''
  type: Conventions
  url: conventions/amari-conventions.yml
- group: auth
  href: https://artifacts.apis.io/amari/authentication/amari-authentication.yml
  title: ''
  type: Authentication
  url: authentication/amari-authentication.yml
- group: agent
  href: https://artifacts.apis.io/amari/llms/amari-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/amari-llms.txt
- group: auth
  href: https://artifacts.apis.io/amari/well-known/amari-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/amari-app-security.txt
- group: agent
  href: https://artifacts.apis.io/amari/well-known/amari-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/amari-well-known.yml
- group: other
  href: https://artifacts.apis.io/amari/hosts/amari-hosts.yml
  title: ''
  type: Hosts
  url: hosts/amari-hosts.yml
- group: build
  href: https://artifacts.apis.io/amari/integrations/amari-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/amari-integration-edges.yml
- group: auth
  href: https://artifacts.apis.io/amari/security/amari-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amari-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://amari.ai/
- group: start
  title: ''
  type: Login
  url: https://app.amari.ai/
- group: agent
  title: ''
  type: MCPServer
  url: https://amari.ai/tools
- group: company
  title: ''
  type: Newsroom
  url: https://amari.ai/news
- group: other
  title: ''
  type: Leadership
  url: https://amari.ai/team
- group: other
  title: ''
  type: CaseStudies
  url: https://amari.ai/case-studies
- group: start
  title: ''
  type: Demo
  url: https://amari.ai/book-a-demo
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://amari.ai/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://amari.ai/terms
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/105017919/
created: '2026-12-09'
description: Amari (amari.ai) builds AI for global trade and customs brokerage. Its platform connects the conversations, operational signals, systems and business rules behind trade work, then coordinates next steps and routes exceptions to people for review. For customs, Amari reads shipment documents such as commercial invoices, packing lists, bills of lading and arrival notices, validates the extracted details and prepares review-ready entries inside a broker's existing workflow. It also offers an Amari MCP Server (access by request) that lets users ask about CargoWise shipments, containers, milestones and parties from ChatGPT or Claude. Co-founded by Sam Basu (CEO) and Arushi Vashist (CTO); backed by First Round Capital.
image: https://framerusercontent.com/images/ZsibLJDhCF4Tn6gulRT7EunalY.png
layout: provider
mcp_servers:
- description: Amari MCP Server product page (CargoWise shipment lookup from ChatGPT or Claude; access by request).
  name: Amari MCP Server
  slug: tools
modified: '2026-12-09'
name: Amari
nav: Providers
network: true
overview: 'Amari is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Customs Brokerage, Global Trade, and Logistics.


  Amari''s developer surface includes authentication and 17 more developer resources.'
plans:
- name: Amari Plans Pricing
  plan_count: 0
  slug: amari-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 0
  name: Amari Rate Limits
  slug: amari-rate-limits
score:
  band: emerging
  composite: 18.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.9
      facet: regulatory
      mean: 15.1
      score: 21.1
      weight: 0.15
    base: 17.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.65
  coverage:
    artifact_dirs: 13
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 67.9
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Amari Authentication
  slug: amari-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Amari Domain Security
  slug: amari-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: amari
tags:
- Company
- Artificial Intelligence
- Customs Brokerage
- Global Trade
- Logistics
- Supply Chain
- Document Processing
- MCP
website: https://amari.ai/
---
