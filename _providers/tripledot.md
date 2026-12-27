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
- group: auth
  href: https://artifacts.apis.io/tripledot/security/tripledot-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tripledot-domain-security.yml
- group: company
  title: Tripledot Games
  type: Website
  url: https://www.tripledotstudios.com/
- group: company
  title: Tripledot Group corporate site
  type: CorporateWebsite
  url: https://tripledot.com/
- group: agent
  href: https://artifacts.apis.io/tripledot/mcp/tripledot-mcp.yml
  title: Tripledot site MCP endpoint (Wix Site Visitor Assistant)
  type: MCPServer
  url: mcp/tripledot-mcp.yml
- group: agent
  href: https://artifacts.apis.io/tripledot/llms/tripledot-llms.txt
  title: Tripledot llms.txt (published by the site)
  type: LLMsTxt
  url: llms/tripledot-llms.txt
- group: company
  title: Tripledot Games blog
  type: Blog
  url: https://www.tripledotstudios.com/blog
- group: build
  title: Tripledot Studios on GitHub
  type: GitHubOrganization
  url: https://github.com/tripledotstudios
- group: company
  title: Careers at Tripledot
  type: Careers
  url: https://www.tripledotstudios.com/careers
- group: commercial
  title: Terms of Service
  type: TermsOfService
  url: https://www.tripledotstudios.com/tos
- group: commercial
  title: Privacy Policy
  type: PrivacyPolicy
  url: https://www.tripledotstudios.com/policy
- group: design
  title: Community Rules
  type: CommunityRules
  url: https://www.tripledotstudios.com/community-rules
- group: other
  title: Tripledot Studios on the Apple App Store
  type: AppStore
  url: https://apps.apple.com/us/developer/tripledot-studios/id1191319103
- group: other
  title: Tripledot Studios on Google Play
  type: GooglePlay
  url: https://play.google.com/store/apps/dev?id=7461875482624565371
- group: company
  title: Tripledot Studios on LinkedIn
  type: LinkedIn
  url: https://www.linkedin.com/company/tripledot-studios/
- group: company
  title: Tripledot Games on X
  type: XTwitter
  url: https://x.com/tripledotgames
- group: company
  title: Tripledot Studios on Facebook
  type: Facebook
  url: https://www.facebook.com/tripledotstudios/
- group: company
  title: Tripledot Studios on Instagram
  type: Instagram
  url: https://www.instagram.com/tripledotstudios/
- group: commercial
  href: https://artifacts.apis.io/tripledot/terms/tripledot-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/tripledot-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/tripledot/privacy/tripledot-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/tripledot-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/tripledot/eligibility/tripledot-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/tripledot-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/tripledot/data-license/tripledot-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/tripledot-data-license.yml
created: '2026-07-17'
description: Tripledot Studios (Tripledot Group) is a London-headquartered mobile games developer and publisher focused on data-driven casual games, with chart-topping titles including Woodoku, Solitaire, Duplica, Wordhop, Solitaire Scapes, Sudoku, Spider Solitaire and Blackjack played by more than 25 million daily active users. Founded as an independent studio and named Best Developer at the Pocket Gamer Mobile Games Awards 2023, Tripledot closed an $800 million acquisition of AppLovin's mobile games studio portfolio (ten studios) on July 1, 2025, and is backed by investors including Lightspeed Venture Partners. Tripledot publishes no first-party developer API, portal or SDKs, but its website ships a real llms.txt and a live, publicly connectable MCP endpoint (the Wix Site Visitor Assistant) for agentic access to site content.
image: https://static.wixstatic.com/media/252a37_92f59b4130da48aba5320e9755469105~mv2.png/v1/fill/w_322,h_88,al_c,q_85/tdsgames-logo2.png
layout: provider
mcp_servers:
- description: Remote MCP server at www.tripledotstudios.com over HTTP; 10 tools listed.
  name: Tripledot site MCP endpoint (Wix Site Visitor Assistant)
  slug: site-visitor-assistant-for-site-tripledot-games
modified: '2026-07-21'
name: Tripledot
nav: Providers
network: true
overview: 'Tripledot is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Gaming, Mobile Games, Casual Games, and Games Publisher.


  Tripledot''s developer surface includes engineering blog and 20 more developer resources.'
random_paper: 23
score:
  band: emerging
  composite: 12.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 12.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.21
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 58.3
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 12.2
  provenance:
    mcp: platform-generated
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/tripledot/tripledot-2026-09-02T164243.png
security:
- kind: domain-security
  name: Tripledot Domain Security
  slug: tripledot-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: tripledot
tags:
- Company
- Gaming
- Mobile Games
- Casual Games
- Games Publisher
- Entertainment
- United Kingdom
website: https://www.tripledotstudios.com/
---
