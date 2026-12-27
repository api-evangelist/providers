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
  type: Website
  url: https://www.playsome.fi
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.playsome.fi/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.playsome.fi/terms-of-service
- group: operate
  title: ''
  type: Support
  url: mailto:support@playsome.fi
- group: agent
  href: https://artifacts.apis.io/playsome/mcp/playsome-mcp.yml
  title: Playsome Wix Site MCP (Site Visitor Assistant)
  type: MCPServer
  url: mcp/playsome-mcp.yml
- group: agent
  href: https://artifacts.apis.io/playsome/llms/playsome-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/playsome-llms.txt
- group: auth
  href: https://artifacts.apis.io/playsome/security/playsome-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/playsome-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/playsome/terms/playsome-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/playsome-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/playsome/privacy/playsome-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/playsome-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/playsome/eligibility/playsome-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/playsome-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/playsome/ai-preferences/playsome-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/playsome-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/playsome/data-license/playsome-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/playsome-data-license.yml
created: '2026-07-17'
description: Playsome (Playsome Ltd. / Playsome Oy) is a Helsinki, Finland mobile game studio that builds free-to-play games combining deep gameplay with polished visuals under the philosophy of making "big games with a small team". Its flagship title is Friends & Dragons, a cooperative multiplayer puzzle-RPG for iOS and Android featuring 150+ collectible heroes and 700+ puzzles and dungeons. The company is backed by gaming-focused venture firms Play Ventures and EQT. Playsome does not publish a traditional developer API, but its Wix-hosted website exposes a live Wix Site MCP endpoint for agentic AI access, letting agents retrieve business details, search the site, and start bookings/purchases without scraping.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/playsome.png
layout: provider
mcp_servers:
- description: Remote MCP server at www.playsome.fi over HTTP; 10 tools listed.
  name: Playsome Wix Site MCP (Site Visitor Assistant)
  slug: playsome-site-visitor-assistant
modified: '2026-07-20'
name: Playsome
nav: Providers
network: true
overview: 'Playsome is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Mobile Gaming, Games, Game Studio, and Free-to-Play.


  Playsome''s developer surface includes support and 11 more developer resources.'
random_paper: 34
score:
  band: emerging
  composite: 12.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 13.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.33
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 58.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - finland
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - nordics
  previous_composite: 12.3
  provenance:
    mcp: platform-generated
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/playsome/playsome-2026-09-02T151504.png
security:
- kind: domain-security
  name: Playsome Domain Security
  slug: playsome-domain-security
  summary_line: TLSv1.3 · HSTS
slug: playsome
tags:
- Company
- Mobile Gaming
- Games
- Game Studio
- Free-to-Play
- Finland
- Consumer
- MCP
website: https://www.playsome.fi
---
