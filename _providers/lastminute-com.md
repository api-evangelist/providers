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
    auth_clarity: false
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
    mcp_server: verified
    mcp_tool_quality: half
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
  score: 11.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/lastminute-com/security/lastminute-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lastminute-com-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/lastminute-com/llms/lastminute-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lastminute-com-llms.txt
- group: company
  title: ''
  type: Website
  url: https://www.lastminute.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.lastminute.com/
- group: company
  title: ''
  type: Blog
  url: https://technology.lastminute.com/
- group: company
  title: ''
  type: BlogRSS
  url: https://technology.lastminute.com/rss.xml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/lastminutedotcom
- group: commercial
  title: ''
  type: TermsOfService
  url: https://corporate.lastminute.com/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://corporate.lastminute.com/privacy-policy/
- group: other
  title: ''
  type: Company
  url: https://corporate.lastminute.com/
- group: company
  title: ''
  type: About
  url: https://corporate.lastminute.com/about-us/who-we-are/
- group: company
  title: ''
  type: Investors
  url: https://corporate.lastminute.com/investors/investors-overview/
- group: company
  title: ''
  type: Press
  url: https://corporate.lastminute.com/media-and-news/press-releases/
- group: company
  title: ''
  type: Careers
  url: https://corporate.lastminute.com/careers/jobs/
- group: company
  title: ''
  type: Partners
  url: https://corporate.lastminute.com/about-us/our-partners/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/lastminute.com/
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/lastminute_com/
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/p/lastminutecom-100064403785386/
- group: commercial
  href: https://artifacts.apis.io/lastminute-com/terms/lastminute-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/lastminute-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/lastminute-com/eligibility/lastminute-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/lastminute-com-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/lastminute-com/data-license/lastminute-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/lastminute-com-data-license.yml
created: '2026-07-17'
description: 'lastminute.com N.V. (SIX Swiss Exchange: LMN) is a European travel-tech group and the regional leader in dynamic holiday packages, operating an online travel agency portfolio that includes lastminute.com, Volagratis, Rumbo, Bravofly, Weg.de, Jetcost and Hotelscan alongside the Forward media/advertising business. The group sells flights, hotels and packaged travel across a global network, and runs an engineering organisation that publishes an open technology blog and a Stoplight-hosted API portal at developers.lastminute.com. That portal is a real partner-facing API surface, but its projects are not anonymously readable — API reference content sits behind a workspace sign-in, so lastminute.com currently exposes no public OpenAPI, SDK, or self-service developer onboarding path.'
image: https://res.cloudinary.com/lastminute-contenthub/v1/DAM/Logos%20%2B%20fonts/SVG/corporate%20website/lastminute
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.lastminute.com over HTTP; 8 tools listed.
  name: lastminute.com MCP Server
  slug: lastminute-com
modified: '2026-07-19'
name: lastminute.com
nav: Providers
network: true
overview: 'lastminute.com is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Travel, Online Travel Agency, and Flights.


  lastminute.com''s developer surface includes engineering blog and 20 more developer resources.'
random_paper: 18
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
    base: 13.12
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.3
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 60.0
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
  previous_composite: 12.3
  provenance:
    mcp: first-party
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
screenshot: https://apis.io/screenshots/lastminute-com/lastminute-com-2026-07-25T224550.png
security:
- kind: domain-security
  name: lastminute.com Domain Security
  slug: lastminute-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: lastminute-com
tags:
- Company
- Consumer
- Travel
- Online Travel Agency
- Flights
- Hotels
- Holiday Packages
- Travel Tech
- E-Commerce
- Europe
website: https://www.lastminute.com
---
