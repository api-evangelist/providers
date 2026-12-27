---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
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
    auth_clarity: open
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 15.7
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Read-only, unauthenticated JSON feed of the cars currently for sale or at auction on Eccasion, filtered and sorted server-side by make and model, budget, registration year, mileage, WLTP range, colour
  name: Eccasion Cars Live Listing API
  slug: eccasion-cars-listing-api
- description: 'Public remote Model Context Protocol server (Streamable HTTP, no authentication) exposing one read-only tool, search_cars, which filters and sorts the same live Eccasion car listing for AI assistants '
  name: Eccasion Cars MCP Server
  slug: eccasion-cars-mcp-server
artifact_total: 7
common:
- group: agent
  href: https://artifacts.apis.io/eccasion-io/llms/eccasion-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/eccasion-io-llms.txt
- group: operate
  href: https://artifacts.apis.io/eccasion-io/changelog/eccasion-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/eccasion-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/eccasion-io/conventions/eccasion-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/eccasion-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/eccasion-io/authentication/eccasion-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/eccasion-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/eccasion-io/conformance/eccasion-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/eccasion-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/eccasion-io/mcp/eccasion-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/eccasion-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/eccasion-io/well-known/eccasion-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/eccasion-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/eccasion-io/hosts/eccasion-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/eccasion-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/eccasion-io/vendors/eccasion-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/eccasion-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/eccasion-io/security/eccasion-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/eccasion-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://eccasion.com/
- group: start
  title: ''
  type: Portal
  url: https://portal.eccasion.io/
- group: docs
  title: ''
  type: Documentation
  url: https://portal.eccasion.io/en/ai-assistants
- group: operate
  title: ''
  type: HelpCenter
  url: https://eccasion.com/en/faq
- group: operate
  title: ''
  type: Support
  url: https://eccasion.com/en/contact
- group: company
  title: ''
  type: About
  url: https://eccasion.com/en/about-us
- group: company
  title: ''
  type: Blog
  url: https://eccasion.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://eccasion.com/en/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://eccasion.com/en/privacy-policy
- group: other
  title: ''
  type: Sitemap
  url: https://portal.eccasion.io/sitemap.xml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/eccasion
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/eccasion_cars
- group: start
  title: ''
  type: MCPRegistry
  url: https://registry.modelcontextprotocol.io/v0/servers?search=io.eccasion.portal/cars
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://eccasion.com/en/privacy-policy
created: '2026-12-24'
description: Eccasion is a Dutch online platform for used, mostly ex-lease electric cars, founded in 2024 by the founders of Swapfiets, selling cars through online auctions and fixed-price buy-now offers with a 12-month warranty and Basis, Choice and Premium condition standards. Its car portal at portal.eccasion.io publishes the live car listing as an unauthenticated read-only JSON feed (cars.json) documented in its llms.txt, and a public remote MCP server (Streamable HTTP, no authentication) with one read-only tool, search_cars, registered in the official MCP Registry as io.eccasion.portal/cars.
image: https://portal.eccasion.io/image-512.png
layout: provider
mcp_servers:
- description: Remote MCP server at portal.eccasion.io; 1 tool listed.
  name: Eccasion cars MCP server
  slug: io-eccasion-portal-cars
modified: '2026-12-25'
name: Eccasion
nav: Providers
network: true
overview: 'Eccasion is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Automotive, Used Cars, Electric Vehicles, Car Auctions, and Marketplace.


  Eccasion''s developer surface includes changelog, authentication, developer portal, documentation, support, engineering blog, and 18 more developer resources.'
plans:
- name: Eccasion Plans Pricing
  plan_count: 0
  slug: eccasion-io-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 0
  name: Eccasion Rate Limits
  slug: eccasion-io-rate-limits
score:
  band: emerging
  composite: 23.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.93
      facet: regulatory
      mean: 15.1
      score: 21.3
      weight: 0.15
    base: 22.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.31
  coverage:
    artifact_dirs: 14
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 37.2
    discoverability: 75.0
    operational_transparency: 14.3
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Eccasion Authentication
  slug: eccasion-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Eccasion Domain Security
  slug: eccasion-io-domain-security
  summary_line: DMARC
slug: eccasion-io
tags:
- Automotive
- Used Cars
- Electric Vehicles
- Car Auctions
- Marketplace
- MCP
- Netherlands
website: https://eccasion.com/
---
