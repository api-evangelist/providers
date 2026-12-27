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
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://corporate.agrostar.in/blog-feed.xml
- group: company
  title: ''
  type: Website
  url: http://corporate.agrostar.in
- group: company
  title: ''
  type: About
  url: https://corporate.agrostar.in/about-us
- group: company
  title: ''
  type: Blog
  url: https://corporate.agrostar.in/blog
- group: operate
  title: ''
  type: Support
  url: https://corporate.agrostar.in/contact
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/agrostar
- group: agent
  href: https://artifacts.apis.io/agrostar/mcp/agrostar-mcp.yml
  title: AgroStar Site MCP
  type: MCPServer
  url: mcp/agrostar-mcp.yml
- group: agent
  href: https://artifacts.apis.io/agrostar/llms/agrostar-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/agrostar-llms.txt
- group: agent
  href: https://artifacts.apis.io/agrostar/well-known/agrostar-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/agrostar-well-known.yml
- group: auth
  href: https://artifacts.apis.io/agrostar/security/agrostar-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/agrostar-domain-security.yml
created: '2026-07-17'
description: AgroStar (Ulink Agritech Private Ltd) is a leading Indian agri-tech company on a mission to help farmers grow more and earn more, sustainably. Founded in Pune, it operates India's largest digital farmer network and agri-inputs platform, serving millions of farmers across Gujarat, Rajasthan, Maharashtra, Madhya Pradesh and Uttar Pradesh through its Kisan (AgriDoctor) mobile app. AgroStar builds a connected ecosystem across the agricultural value chain — farm advisory, quality agri-inputs, omnichannel retail access and global market linkages — backed by data and agronomy expertise, with a focus on climate-smart agriculture, water conservation and reducing food waste. It is a portfolio company of Accel. AgroStar's public corporate site is Wix-powered and exposes a hosted Model Context Protocol (MCP) endpoint plus an /llms.txt for agentic AI access to public site content; it does not publish a developer-facing product API.
image: https://static.wixstatic.com/media/97db43_dc476728cd6b43c69a97301defb926f3~mv2.png/v1/fill/w_192,h_192,lg_1,usm_0.66_1.00_0.01/97db43_dc476728cd6b43c69a97301defb926f3~mv2.png
layout: provider
mcp_servers:
- description: AgroStar's public corporate site (corporate.agrostar.in) is Wix-powered and exposes a hosted Model Context Protocol (MCP) endpoint for agentic AI access to live, public site content and business solut
  name: AgroStar Site MCP
  slug: agrostar-site
modified: '2026-10-06'
name: Agrostar
nav: Providers
network: true
overview: 'Agrostar is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Mobile, Agriculture, AgTech, and Farming.


  Agrostar''s developer surface includes engineering blog, support, and 8 more developer resources.'
random_paper: 27
score:
  band: minimal
  composite: 6.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 7.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.08
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 58.3
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - india
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - india-south-asia
  previous_composite: 6.1
  provenance:
    mcp: platform-generated
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/agrostar/agrostar-2026-07-25T195325.png
security:
- kind: domain-security
  name: Agrostar Domain Security
  slug: agrostar-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: agrostar
tags:
- Company
- Mobile
- Agriculture
- AgTech
- Farming
- India
- Farmer Advisory
- Agri Inputs
- Marketplace
website: http://corporate.agrostar.in
---
