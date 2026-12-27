---
access_model:
  confidence: low
  gated: private
  gated_source:
  - x-api-posture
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: Blog
  url: https://www.envicoreinc.com/news
- group: company
  title: ''
  type: BlogRSS
  url: https://www.envicoreinc.com/blog-feed.xml
- group: auth
  href: https://artifacts.apis.io/envicore/security/envicore-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/envicore-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/envicore/mcp/envicore-mcp.yml
  title: EnviCore Site MCP (Wix)
  type: MCPServer
  url: mcp/envicore-mcp.yml
- group: agent
  href: https://artifacts.apis.io/envicore/llms/envicore-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/envicore-llms.txt
- group: agent
  href: https://artifacts.apis.io/envicore/well-known/envicore-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/envicore-well-known.yml
- group: company
  title: ''
  type: Website
  url: https://envicoreinc.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.envicoreinc.com/privacy-policy
created: '2026-07-17'
description: 'EnviCore is a Calgary, Alberta based sustainability and materials-technology company, backed by Techstars, that produces low-carbon supplementary cementitious materials for the mining and construction industries. Its low-temperature process repurposes industrial waste, mine tailings, clays, and pozzolans into valuable cement replacements, reducing CO2 emissions and supporting a circular economy. EnviCore does not publish a developer API, but its public website exposes an agentic surface: a published llms.txt and a live Wix Site MCP endpoint for AI-agent access to public site content.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/envicore.png
layout: provider
mcp_servers:
- description: Remote MCP server at www.envicoreinc.com over HTTP; 9 tools listed.
  name: EnviCore Site MCP (Wix)
  slug: envicore-site
modified: '2026-10-06'
name: EnviCore
nav: Providers
network: true
overview: 'EnviCore is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Sustainability, Cleantech, Construction Materials, and Cement.


  EnviCore''s developer surface includes engineering blog and 7 more developer resources.'
random_paper: 19
score:
  band: minimal
  composite: 6.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.55
      facet: regulatory
      mean: 15.1
      score: 4.8
      weight: 0.15
    base: 7.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.45
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 58.3
    operational_transparency: 0.0
  previous_composite: 6.4
  provenance:
    mcp: platform-generated
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/envicore/envicore-2026-07-25T213447.png
security:
- kind: domain-security
  name: EnviCore Domain Security
  slug: envicore-domain-security
  summary_line: TLSv1.3 · HSTS
slug: envicore
tags:
- Company
- Sustainability
- Cleantech
- Construction Materials
- Cement
- Mining
- Circular Economy
- Carbon Reduction
- MCP
website: https://envicoreinc.com/
---
