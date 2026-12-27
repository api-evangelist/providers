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
    agent_skills: documented
    agentic_access: false
    agentic_commerce: platform
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: derived
    markdown_negotiation: na
    mcp_registry_listing: na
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 15.8
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Backcountry, a CSC Generation brand, publishes a Universal Commerce Protocol merchant profile at its own /.well-known/ucp declaring UCP 2026-01-23 with both REST and MCP transports for the shopping se
  name: Backcountry Agent Commerce (UCP)
  slug: backcountry-agent-commerce-ucp
- description: Seattle Coffee Gear, a CSC Generation brand, publishes a Universal Commerce Protocol merchant profile at /.well-known/ucp declaring UCP 2026-04-08 (Shopify-native) with MCP and embedded transports, pl
  name: Seattle Coffee Gear Agent Commerce (UCP)
  slug: seattle-coffee-gear-agent-commerce-ucp
artifact_total: 6
common:
- group: company
  title: ''
  type: Blog
  url: https://www.cscgeneration.com/blog/
- group: auth
  href: https://artifacts.apis.io/csc-generation/security/csc-generation-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/csc-generation-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.cscgeneration.com/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/csc-generation/
- group: company
  title: ''
  type: Careers
  url: https://www.cscgeneration.com/careers
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/csc-generation_stock/
- group: agent
  href: https://artifacts.apis.io/csc-generation/well-known/csc-generation-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/csc-generation-well-known.yml
- group: agent
  href: https://artifacts.apis.io/csc-generation/mcp/csc-generation-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/csc-generation-mcp.yml
- group: build
  href: https://artifacts.apis.io/csc-generation/mcp/csc-generation-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/csc-generation-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/csc-generation/llms/csc-generation-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/csc-generation-llms.txt
- group: design
  href: https://artifacts.apis.io/csc-generation/conventions/csc-generation-conventions.yml
  title: ''
  type: Conventions
  url: conventions/csc-generation-conventions.yml
- group: design
  href: https://artifacts.apis.io/csc-generation/conventions/csc-generation-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/csc-generation-conventions.yml
- group: auth
  href: https://artifacts.apis.io/csc-generation/authentication/csc-generation-authentication.yml
  title: ''
  type: Authentication
  url: authentication/csc-generation-authentication.yml
- group: design
  href: https://artifacts.apis.io/csc-generation/errors/csc-generation-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/csc-generation-problem-types.yml
- group: design
  href: https://artifacts.apis.io/csc-generation/conformance/csc-generation-conformance.yml
  title: ''
  type: Conformance
  url: conformance/csc-generation-conformance.yml
- group: design
  href: https://artifacts.apis.io/csc-generation/lifecycle/csc-generation-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/csc-generation-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/csc-generation/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/csc-generation/terms/csc-generation-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/csc-generation-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/csc-generation/eligibility/csc-generation-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/csc-generation-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/csc-generation/data-license/csc-generation-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/csc-generation-data-license.yml
created: '2026-08-01'
description: CSC Generation is an AI-native retail holding company that acquires overlooked store- and catalogue-based retailers and rebuilds them on Genesis, its agent-orchestrated operating platform. Genesis combines a Data Fabric — a Data Management Platform that ingests and normalizes data across every brand without replatforming, and a Data Intelligence Platform that turns it into decision-ready signals for operators and AI agents — with an automation engine, proprietary retail AI tools, and centralized shared services covering customer experience, supply chain, technology and compliance. The company powers 13 brands and more than $1B in revenue, including Backcountry, Competitive Cyclist, Steep & Cheap, MotoSport, BikeTiresDirect, Level Nine Sports, Sur La Table, One Kings Lane, Seattle Coffee Gear and Home Consignment Center, and operates from Chicago, Austin, Los Angeles, Toronto, Seattle and Salt Lake City. CSC Generation publishes no corporate developer API; its machine-readable
  surface is per-brand — portfolio storefronts advertise Universal Commerce Protocol (UCP) merchant profiles at /.well-known/ucp that point agents at MCP endpoints for catalog search, cart and checkout.
image: https://www.cscgeneration.com/lovable-uploads/eccc3cb7-1376-4c88-a582-2a4ca479b43e.png
layout: provider
mcp_servers:
- description: CSC Generation does not publish a corporate MCP server, but two of its portfolio brands advertise live Model Context Protocol endpoints through Universal Commerce Protocol (UCP) merchant profiles serv
  name: CSC Generation MCP Server
  slug: csc-generation-mcp-yml
modified: '2026-10-06'
name: CSC Generation
nav: Providers
network: true
overview: 'CSC Generation is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Retail, E-Commerce, Agentic Commerce, and Artificial Intelligence.


  CSC Generation''s developer surface includes engineering blog, authentication, and 18 more developer resources.'
random_paper: 26
score:
  band: emerging
  composite: 20.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    base: 19.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.13
  coverage:
    artifact_dirs: 17
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 25.0
    discoverability: 75.0
    operational_transparency: 0.0
  previous_composite: 20.1
  provenance:
    conformance: first-party
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/csc-generation/csc-generation-2026-08-07T163939.png
security:
- kind: authentication
  name: CSC Generation Authentication
  slug: csc-generation-authentication
  summary_line: apiKey/agent-profile-handshake · 2 schemes
- kind: domain-security
  name: CSC Generation Domain Security
  slug: csc-generation-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: Buy from a CSC Generation brand store as an agent
  slug: csc-generation-agent-commerce-checkout
  url: https://artifacts.apis.io/csc-generation/skills/csc-generation-agent-commerce-checkout.md
slug: csc-generation
tags:
- Company
- Retail
- E-Commerce
- Agentic Commerce
- Artificial Intelligence
- Universal Commerce Protocol
- MCP
- Holding Company
- Shopping
website: https://www.cscgeneration.com/
---
