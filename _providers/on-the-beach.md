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
  score: 3.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://www.onthebeachgroupplc.com/rss/financial-calendar
- group: agent
  href: https://artifacts.apis.io/on-the-beach/mcp/on-the-beach-mcp.yml
  title: On the Beach ChatGPT App (MCP, distribution-gated)
  type: MCPServer
  url: mcp/on-the-beach-mcp.yml
- group: agent
  href: https://artifacts.apis.io/on-the-beach/well-known/on-the-beach-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/on-the-beach-well-known.yml
- group: agent
  href: https://artifacts.apis.io/on-the-beach/llms/on-the-beach-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/on-the-beach-llms.txt
- group: build
  href: https://artifacts.apis.io/on-the-beach/packages/on-the-beach-packages.yml
  title: ''
  type: Packages
  url: packages/on-the-beach-packages.yml
- group: auth
  href: https://artifacts.apis.io/on-the-beach/security/on-the-beach-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/on-the-beach-domain-security.yml
- group: operate
  title: Help centre
  type: Support
  url: https://help.onthebeach.co.uk/hc/en-gb
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.onthebeach.co.uk/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.onthebeach.co.uk/privacy
- group: other
  title: Affiliate programme (Partnerize / Awin)
  type: AffiliateProgram
  url: https://www.onthebeach.co.uk/affiliates
- group: company
  title: ''
  type: Website
  url: https://www.onthebeachgroupplc.com/
- group: company
  title: ''
  type: ConsumerWebsite
  url: https://www.onthebeach.co.uk/
- group: company
  title: ''
  type: About
  url: https://www.onthebeachgroupplc.com/about-us/who-we-are
- group: other
  title: ''
  type: Strategy
  url: https://www.onthebeachgroupplc.com/about-us/strategy
- group: company
  title: ''
  type: InvestorRelations
  url: https://www.onthebeachgroupplc.com/investor-centre
- group: other
  title: ''
  type: AnnualReport
  url: https://www.onthebeachgroupplc.com/~/media/Files/O/On-The-Beach/investor-docs/results-and-presentations/on-the-beach-group-final-results-2025.pdf
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/onthebeach
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/on-the-beach
- group: operate
  title: ''
  type: Contact
  url: https://www.onthebeachgroupplc.com/contact
created: '2026-07-28'
description: 'On the Beach Group plc (LSE: OTB) is a Manchester-headquartered online travel agent and the United Kingdom''s largest online short-haul beach package holiday specialist, founded in 2004 by Simon Cooper and registered at Aeroworks, 5 Adair Street, Manchester M1 2NQ. It sits on the demand side of the travel distribution chain: an asset-light dynamic packager that buys real-time seats from 42 airlines and hotel inventory from bedbanks and direct hotel contracts, combines them into ATOL-protected packages, and sells them direct to UK and Republic of Ireland consumers through onthebeach.co.uk, sunshine.co.uk and its mobile app. FY25 total transaction value was GBP 1.25bn across 1.7 million customers. It is a consumer of other operators'' distribution APIs rather than a publisher of its own - it was the first UK OTA to take a direct NDC connection to Emirates'' Online B2B API in 2019 and signed a direct Ryanair "Approved OTA" partnership in 2024 - and it explicitly bypasses the GDS
  layer entirely. Its API posture as a producer is almost non-existent. The FY25 results describe an "API-first microservices architecture" and a proprietary Hotel Discovery Cache managing more than 5 billion hotel prices, but none of that surface is published: there is no developer portal, no API documentation, no OpenAPI or other machine-readable contract, no partner or trade API, and no self-serve access of any kind. Its only remaining B2B channel, Classic Collection, was put into orderly wind-down on 23 September 2025. The single exception, and the first externally addressable machine surface the company has ever shipped, is a ChatGPT App launched on 1 April 2026 - claimed as the first by a UK OTA - which serves live, bookable package combinations to ChatGPT users over MCP. That surface is distribution-gated rather than developer-facing: no endpoint, tool list, schema, auth flow or terms are documented, and a deliberate mcp.onthebeach.co.uk host exists but is Cloudflare WAF-blocked to
  every probe.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
layout: provider
mcp_servers:
- description: On the Beach shipped a ChatGPT App on 1 April 2026, claiming to be the first UK online travel agent to connect to ChatGPT Apps. ChatGPT Apps are served by an MCP server (OpenAI Apps SDK), so this is O
  name: On the Beach ChatGPT App (MCP, distribution-gated)
  slug: on-the-beach
modified: '2026-10-06'
name: On the Beach
nav: Providers
network: true
overview: 'On the Beach is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Travel, United Kingdom, OTA, Online Travel Agency, and Booking.


  On the Beach''s developer surface includes support and 18 more developer resources.'
random_paper: 11
score:
  band: minimal
  composite: 9.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 10.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.22
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 51.7
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 9.2
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/on-the-beach/on-the-beach-2026-08-07T190211.png
security:
- kind: domain-security
  name: On the Beach Domain Security
  slug: on-the-beach-domain-security
  summary_line: TLSv1.3 · HSTS
slug: on-the-beach
tags:
- Travel
- United Kingdom
- OTA
- Online Travel Agency
- Booking
- Package Holidays
- Aviation
- Airlines
- Distribution
- NDC
- Hotels
- Hospitality
- MCP
- Artificial Intelligence
website: https://www.onthebeachgroupplc.com/
---
