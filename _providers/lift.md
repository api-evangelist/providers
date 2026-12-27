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
    auth_clarity: bearer
    cli: na
    consent_identity: signal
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 6.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: The public Model Context Protocol endpoint served by LIFT Aircraft's Wix-hosted site. Exposes nine tools that let an agent read business details, search the site, read the installed Wix business-solut
  name: LIFT Aircraft Site MCP
  slug: site-mcp
artifact_total: 5
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://www.liftaircraft.com/blog-feed.xml
- group: company
  title: ''
  type: Website
  url: https://www.liftaircraft.com
- group: agent
  href: https://artifacts.apis.io/lift/mcp/lift-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/lift-mcp.yml
- group: agent
  href: https://artifacts.apis.io/lift/llms/lift-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lift-llms.txt
- group: agent
  href: https://artifacts.apis.io/lift/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/lift/authentication/lift-authentication.yml
  title: ''
  type: Authentication
  url: authentication/lift-authentication.yml
- group: auth
  href: https://artifacts.apis.io/lift/security/lift-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lift-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://www.liftaircraft.com/news
- group: operate
  title: ''
  type: Support
  url: https://www.liftaircraft.com/faq
- group: commercial
  title: ''
  type: Pricing
  url: https://www.liftaircraft.com/plans-pricing
created: '2026-07-17'
description: LIFT Aircraft is an Austin, Texas experiential aviation company founded by former Boeing engineer Matt Chasen, built around HEXA — an amphibious electric vertical take-off and landing aircraft with eighteen independent electric motors and propellers, a 432lb carbon fibre airframe, a triply redundant autopilot flown with a single three-axis joystick, an autonomous ballistic parachute, and enough redundancy to fly and land safely with up to six motors disabled. Because HEXA is compliant with the FAA's powered ultralight classification, no pilot's licence is required, and LIFT sells flight as a paid experience rather than selling aircraft — a short training session followed by a solo flight from waterfront bases in Austin and other US cities. The company has raised over $25 million from venture capital, accredited investors and US government grants, has worked with the US Air Force Agility Prime programme and the US Army, and has begun the FAA type certification process for a commercial
  edition. LIFT publishes no developer REST API or OpenAPI; its only machine-readable surface is a live, unauthenticated Model Context Protocol endpoint and an llms.txt served by its Wix-hosted site.
image: https://static.wixstatic.com/media/9f6a5c_257a4a5e996e4aa5bccb028fdb90388b%7Emv2.png/v1/fill/w_192%2Ch_192%2Clg_1%2Cusm_0.66_1.00_0.01/9f6a5c_257a4a5e996e4aa5bccb028fdb90388b%7Emv2.png
layout: provider
mcp_servers:
- description: Remote MCP server at www.liftaircraft.com over HTTP; 10 tools listed.
  name: LIFT Aircraft MCP Server
  slug: lift-aircraft-site
modified: '2026-10-06'
name: LIFT Aircraft
nav: Providers
network: true
overview: 'LIFT Aircraft is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Aviation, eVTOL, Electric Aircraft, and Urban Air Mobility.


  LIFT Aircraft''s developer surface includes authentication, engineering blog, support, pricing, and 6 more developer resources.'
random_paper: 31
score:
  band: emerging
  composite: 12.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 15.1
      score: 7.8
      weight: 0.15
    base: 13.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.17
  coverage:
    artifact_dirs: 10
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.3
    discoverability: 75.0
    operational_transparency: 0.0
  previous_composite: 12.2
  provenance:
    mcp: platform-generated
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lift/lift-2026-07-25T225052.png
security:
- kind: authentication
  name: LIFT Aircraft Authentication
  slug: lift-authentication
  summary_line: none/bearer · 2 schemes
- kind: domain-security
  name: LIFT Aircraft Domain Security
  slug: lift-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: Book a HEXA flight experience
  slug: lift-book-a-hexa-flight
  url: https://artifacts.apis.io/lift/skills/lift-book-a-hexa-flight.md
slug: lift
tags:
- Company
- Aviation
- eVTOL
- Electric Aircraft
- Urban Air Mobility
- Aerospace
- Transportation
- Experiential Entertainment
- Booking
- MCP
website: https://www.liftaircraft.com
---
