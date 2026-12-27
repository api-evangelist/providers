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
  band: human-only
  dimensions:
    agent_card: false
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 4.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The Model Context Protocol endpoint served on Botrista's Wix-hosted content site (botrista.info). It is a platform-provided site MCP — supplied by the Wix website builder rather than authored by Botri
  name: Botrista Site MCP
  slug: site-mcp
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/botrista/security/botrista-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/botrista-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/botrista/mcp/botrista-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/botrista-mcp.yml
- group: agent
  href: https://artifacts.apis.io/botrista/llms/botrista-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/botrista-llms.txt
- group: design
  href: https://artifacts.apis.io/botrista/conformance/botrista-conformance.yml
  title: ''
  type: Conformance
  url: conformance/botrista-conformance.yml
- group: company
  title: ''
  type: Website
  url: https://botrista.com/
- group: company
  title: ''
  type: Blog
  url: https://www.botrista.info/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://www.botrista.info/blog-feed.xml
- group: operate
  title: ''
  type: Support
  url: https://botrista.com/frequently-asked-questions/
- group: start
  title: ''
  type: Login
  url: https://cloudbar.botrista.io/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://botrista.com/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://botrista.com/privacy-policy/
- group: other
  title: ''
  type: Resources
  url: https://botrista.com/resources/
- group: company
  title: ''
  type: Jobs
  url: https://botrista.com/careers/jobs/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/botrista
- group: company
  title: ''
  type: CrunchBase
  url: https://www.crunchbase.com/organization/botrista-technology-inc
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/botrista_stock/
- group: other
  href: https://artifacts.apis.io/botrista/privacy/botrista-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/botrista-privacy-policy.yml
created: '2026-08-02'
description: 'Botrista, Inc. is a San Francisco based beverage-automation company founded in 2017 that builds the DrinkBot robotic beverage dispenser and the CloudBar cloud platform behind it. The DrinkBot automates craft beverages — infused teas, flavored lemonades, iced coffees and mocktails — dispensing a drink in roughly twenty seconds from a touchscreen order, and every unit is internet connected so it pulls recipes, reports consumption, tracks ingredient levels and pushes maintenance alerts back to Botrista. CloudBar is the operator-facing web application used by restaurant, campus dining, convenience and theme-park operators to manage recipes, inventory replenishment and sales/menu performance analytics across a fleet of machines, alongside a separate Botrista Data Portal. Botrista sells beverage automation as a service rather than as a developer platform: as of this profiling pass it publishes no public developer portal, no API reference and no machine-readable API contract, and
  POS integrations are handled case-by-case through its commercial team.'
image: https://static.wixstatic.com/media/3e2957_4cab0c5391c3485993af28df133a1162%7Emv2.jpg/v1/fit/w_2500,h_1330,al_c/3e2957_4cab0c5391c3485993af28df133a1162%7Emv2.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at www.botrista.info over HTTP; 9 tools listed.
  name: Botrista MCP Server
  slug: botrista-site-mcp
modified: '2026-08-02'
name: Botrista
nav: Providers
network: true
overview: 'Botrista is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Robotics, Beverages, Food Service, and Automation.


  Botrista''s developer surface includes engineering blog, support, and 15 more developer resources.'
random_paper: 32
score:
  band: emerging
  composite: 11.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 15.1
      score: 6.9
      weight: 0.15
    base: 13.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.89
  coverage:
    artifact_dirs: 10
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 75.0
    operational_transparency: 0.0
  previous_composite: 11.9
  provenance:
    conformance: first-party
    mcp: platform-generated
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/botrista/botrista-2026-08-07T162727.png
security:
- kind: domain-security
  name: Botrista Domain Security
  slug: botrista-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: botrista
tags:
- Company
- Robotics
- Beverages
- Food Service
- Automation
- Restaurant Technology
- IoT
- Hardware
website: https://botrista.com/
---
