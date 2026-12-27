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
    markdown_negotiation: true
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'The Model Context Protocol endpoint that Kitopi''s Wix-hosted website exposes for agentic AI access. It is a platform-provided (Wix) site assistant server rather than a Kitopi product API: it lets an a'
  name: Kitopi Site MCP
  slug: site-mcp
artifact_total: 5
common:
- group: auth
  href: https://artifacts.apis.io/kitopi/security/kitopi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kitopi-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.kitopi.com/
- group: docs
  title: ''
  type: Documentation
  url: https://dev.wix.com/docs/develop-websites/articles/get-started/about-the-wix-site-mcp
- group: company
  title: ''
  type: Blog
  url: https://www.kitopi.com/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://www.kitopi.com/blog-feed.xml
- group: company
  title: ''
  type: Newsroom
  url: https://www.kitopi.com/newsroom
- group: company
  title: ''
  type: About
  url: https://www.kitopi.com/our-story
- group: other
  title: ''
  type: Technology
  url: https://www.kitopi.com/tech
- group: company
  title: ''
  type: Careers
  url: https://www.kitopi.com/careers
- group: other
  title: ''
  type: JobBoard
  url: https://jobs.lever.co/kitopi/
- group: company
  title: ''
  type: Partners
  url: https://www.kitopi.com/franchise
- group: other
  title: ''
  type: Products
  url: https://www.kitopi.com/brands
- group: other
  title: ''
  type: Leadership
  url: https://www.kitopi.com/leadership
- group: operate
  title: ''
  type: Support
  url: mailto:info@kitopi.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.kitopi.com/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.kitopi.com/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/kitopi/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/kitopihq
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/thisiskitopi/
- group: agent
  href: https://artifacts.apis.io/kitopi/mcp/kitopi-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/kitopi-mcp.yml
- group: agent
  href: https://artifacts.apis.io/kitopi/llms/kitopi-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kitopi-llms.txt
- group: agent
  href: https://artifacts.apis.io/kitopi/well-known/kitopi-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kitopi-well-known.yml
- group: design
  href: https://artifacts.apis.io/kitopi/conventions/kitopi-conventions.yml
  title: ''
  type: Conventions
  url: conventions/kitopi-conventions.yml
- group: auth
  href: https://artifacts.apis.io/kitopi/authentication/kitopi-authentication.yml
  title: ''
  type: Authentication
  url: authentication/kitopi-authentication.yml
- group: design
  href: https://artifacts.apis.io/kitopi/conformance/kitopi-conformance.yml
  title: ''
  type: Conformance
  url: conformance/kitopi-conformance.yml
- group: design
  href: https://artifacts.apis.io/kitopi/lifecycle/kitopi-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/kitopi-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/kitopi/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
created: '2026-07-17'
description: Kitopi is a Dubai-headquartered, tech-powered multi-brand restaurant and cloud kitchen platform that discovers, creates and curates homegrown F&B brands for the MENA region. It operates over 200 restaurant and delivery-only outlets across the UAE, Saudi Arabia, Bahrain, Qatar and Kuwait with more than 6,000 employees, and runs a Global Customer Experience center in Dubai plus a 100-plus person technology hub in Krakow, Poland. Kitopi's differentiator is its in-house Smart Kitchen Operating System (SKOS), a suite of applications that optimizes every aspect of cloud-kitchen operations in real time to maximize throughput and utilization for its restaurant partners, letting a brand scale into a new market in roughly 14 days. Kitopi is a SoftBank Vision Fund portfolio company. It publishes no public product or partner developer API; its only machine-readable surface is a Wix-provided site MCP endpoint and an llms.txt agent-access declaration on www.kitopi.com.
image: https://static.wixstatic.com/media/eef487_23715ab360904fa2b3be013b50cad3d3%7Emv2.jpg/v1/fit/w_2500,h_1330,al_c/eef487_23715ab360904fa2b3be013b50cad3d3%7Emv2.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at www.kitopi.com over HTTP; 9 tools listed.
  name: Site Visitor Assistant for site "Kitopi"
  slug: site-visitor-assistant-for-site-kitopi
modified: '2026-07-19'
name: Kitopi
nav: Providers
network: true
overview: 'Kitopi is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Food and Beverage, Cloud Kitchen, and Restaurant.


  Kitopi''s developer surface includes documentation, engineering blog, support, authentication, and 23 more developer resources.'
random_paper: 16
score:
  band: emerging
  composite: 20.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    base: 19.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.22
  coverage:
    artifact_dirs: 13
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 29.7
    discoverability: 78.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-arab-emirates
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - mena
    - middle-east
  previous_composite: 20.2
  provenance:
    conformance: first-party
    mcp: platform-generated
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kitopi/kitopi-2026-07-25T223911.png
security:
- kind: authentication
  name: Kitopi Authentication
  slug: kitopi-authentication
  summary_line: none/bearer-visitor-token · 2 schemes
- kind: domain-security
  name: Kitopi Domain Security
  slug: kitopi-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: Look up Kitopi business and site information over MCP
  slug: kitopi-site-mcp-lookup
  url: https://artifacts.apis.io/kitopi/skills/kitopi-site-mcp-lookup.md
slug: kitopi
tags:
- Company
- Consumer
- Food and Beverage
- Cloud Kitchen
- Restaurant
- Food Delivery
- Hospitality
- Middle East
- Logistics
website: https://www.kitopi.com/
---
