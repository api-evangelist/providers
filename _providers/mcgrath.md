---
access_model:
  confidence: high
  label: No published API · No developer onboarding
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - probe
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
    mcp_server: false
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
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/mcgrath/security/mcgrath-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mcgrath-domain-security.yml
- group: design
  href: https://artifacts.apis.io/mcgrath/conformance/mcgrath-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mcgrath-conformance.yml
- group: agent
  href: https://artifacts.apis.io/mcgrath/llms/mcgrath-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mcgrath-llms.txt
- group: company
  title: ''
  type: Website
  url: https://www.mcgrath.com.au/
- group: company
  title: ''
  type: About
  url: https://www.mcgrath.com.au/about-us
- group: operate
  title: ''
  type: Contact
  url: https://www.mcgrath.com.au/contact-us
- group: other
  title: ''
  type: Offices
  url: https://www.mcgrath.com.au/offices
- group: other
  title: ''
  type: Agents
  url: https://www.mcgrath.com.au/agents
- group: company
  title: ''
  type: Careers
  url: https://www.mcgrath.com.au/join-us
- group: company
  title: ''
  type: LinkedIn
  url: https://au.linkedin.com/company/mcgrath-estate-agents
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/McGrathEstateAgents/
- group: other
  title: ''
  type: Robots
  url: https://www.mcgrath.com.au/robots.txt
- group: company
  title: ''
  type: Blog
  url: https://www.mcgrath.com.au/articles
- group: other
  title: ''
  type: Research
  url: https://www.mcgrath.com.au/mcgrath-report
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.mcgrath.com.au/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.mcgrath.com.au/terms
- group: other
  title: ''
  type: Sitemap
  url: https://www.mcgrath.com.au/sitemap/general.xml
- group: other
  title: ''
  type: X
  url: https://x.com/mcgrathestate
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/mcgrathestateagents/
- group: commercial
  href: https://artifacts.apis.io/mcgrath/terms/mcgrath-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/mcgrath-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/mcgrath/privacy/mcgrath-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/mcgrath-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/mcgrath/data-license/mcgrath-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/mcgrath-data-license.yml
created: '2026-07-26'
description: 'McGrath is one of Australia''s largest residential real estate brokerage networks, founded in Sydney in 1988 by John McGrath and operating a mixed company-owned and franchise network of roughly 118 offices across New South Wales, Queensland, the ACT, Victoria and Tasmania. Its business lines span residential sales, property management and rentals, projects and new-development marketing, rural and livestock, an Asia Desk for offshore buyers, and mortgage broking through Oxygen Home Loans. Listed on the ASX in 2015 as McGrath Limited (ASX:MEA), it was acquired in June 2024 by a consortium of Knight Frank Australia and New Zealand''s Bayleys for A$95.5m and delisted from the ASX on 28 June 2024. McGrath sits on the demand side of the Australian property value chain: it is a brokerage that publishes listings into the REA Group (realestate.com.au) and Domain portal duopoly, settles transactions over the PEXA electronic conveyancing network, and consumes valuation data from PropTrack
  and CoreLogic rather than producing any of those rails itself. Its API posture is honestly nil. No developer portal exists — developer., developers., api., docs., feeds., data. and portal. subdomains of mcgrath.com.au all fail to resolve (NXDOMAIN), and /developers, /api, /docs, /api-docs, /openapi.json, /swagger.json, /$metadata and /.well-known/openid-configuration all return HTTP 404. RESO — the only genuinely mandated machine-readable real estate contract anywhere in this study — is a North American standard driven by NAR and MLS membership; it has no Australian counterpart and McGrath has no RESO Web API or Data Dictionary certification, no OData surface, and no Universal Property Identifier usage. The only interoperability standards McGrath demonstrably implements are robots.txt and twelve XML sitemaps; every /.well-known/ document probed — security.txt, openid-configuration, oauth-authorization-server, api-catalog, ai-plugin.json — and /llms.txt return 404. Its robots.txt enumerates
  twenty crawler groups including GPTBot, ChatGPT-User, OAI-SearchBot, ClaudeBot, PerplexityBot, Google-Extended, CCBot and Bytespider, but under RFC 9309 group-matching rules those named AI agents are disallowed only from Google Maps JS/RPC paths — the /properties/ and /search/ disallow lands solely on User-agent: *, so the listing corpus is nominally open to the named AI crawlers and closed to generic ones, while the properties-buy/sold/rent/leased sitemaps advertise those same URLs. Reachability is the harder gate: www.mcgrath.com.au sits behind a Vercel Security Checkpoint that answers scripted clients with HTTP 429 and a browser challenge on every path, so no unattended agent can read the site regardless of robots.txt. The listing inventory is a marketing asset routed to portals under commercial agreements, not a developer surface.'
layout: provider
modified: '2026-07-26'
name: McGrath
nav: Providers
network: true
overview: 'McGrath is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Real Estate, Australia, Property Listings, Brokerage, and Residential Real Estate.


  McGrath''s developer surface includes engineering blog and 21 more developer resources.'
random_paper: 22
score:
  band: minimal
  composite: 8.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.8
      facet: regulatory
      mean: 20.6
      score: 15.3
      weight: 0.15
    base: 9.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.27
  coverage:
    artifact_dirs: 11
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 1.2
    discoverability: 44.6
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - australia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - anz
  previous_composite: 8.3
  provenance:
    conformance: derived
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 15.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/mcgrath/mcgrath-2026-10-11T191136.png
security:
- kind: domain-security
  name: McGrath Domain Security
  slug: mcgrath-domain-security
  summary_line: TLSv1.3 · DMARC
slug: mcgrath
tags:
- Real Estate
- Australia
- Property Listings
- Brokerage
- Residential Real Estate
- Property Management
- Rentals
- Mortgage
website: https://www.mcgrath.com.au/
---
