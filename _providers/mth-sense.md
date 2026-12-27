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
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/mth-sense/security/mth-sense-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mth-sense-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/mth-sense/plans/mth-sense-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mth-sense-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/mth-sense/llms/mth-sense-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mth-sense-llms.txt
- group: company
  title: ''
  type: Website
  url: https://mthsense.com/
- group: start
  title: ''
  type: Login
  url: https://mthsense.com/login.html
- group: operate
  title: ''
  type: FAQ
  url: https://mthsense.com/faq.html
- group: operate
  title: ''
  type: Support
  url: https://mthsense.com/contact.html
coverage:
  checked: '2026-08-12'
  detail: RevSense sells a managed publisher yield-optimization service, not an interface — its own FAQ describes RevSense using a publisher's handed-over ad-server and SSP credentials to drive Google Ad Manager, OpenX and PubMatic on their behalf, and the whole company web presence is a five-page static marketing site (last copyright 2017) where /openapi.json, /docs, /developers, /llms.txt and /robots.txt all 404, every /.well-known/ path answers an Apache content-negotiation 300, and api., docs., developer., app., portal. and dashboard. subdomains are all NXDOMAIN.
  evidence:
  - status: 404
    url: https://mthsense.com/openapi.json
  - status: 404
    url: https://mthsense.com/developers
  - status: 300
    url: https://mthsense.com/.well-known/api-catalog
  - status: 200
    url: https://mthsense.com/faq.html
  - status: 200
    url: https://mthsense.com/pricing.html
  reason: no-developer-program
  state: none
created: '2026-07-17'
description: mth Sense (Mth Sense Inc.), operating as RevSense, is a mobile ad-technology company founded in 2011 by Mandar Agte and Mohan Balachandran and backed by Y Combinator (Summer 2012). It began as a mobile on-device profiling and ad-serving platform that inferred demographic and psychographic audience profiles from app-usage data, and has evolved into a programmatic yield and revenue-optimization platform for digital publishers. The RevSense product suite provides machine-learning yield optimization (real-time price floors, frequency caps, geo controls), automated header-bidding tag management, a unified reporting and data platform aggregating ad-server and demand-partner data, and one-click demand/buyer integration. mth Sense markets to publishers, agencies, SSPs, ad networks, and advertisers, and will build private exchanges with an RTB engine and common reporting dashboards. As of this profile the company publishes a static marketing website with no public developer portal, API
  documentation, or SDKs.
image: https://mthsense.com/images/logo.svg
layout: provider
modified: '2026-08-12'
name: mth Sense
nav: Providers
network: true
overview: 'mth Sense is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Advertising, AdTech, Programmatic Advertising, and Ad Server.


  mth Sense''s developer surface includes FAQ, support, and 5 more developer resources.'
plans:
- name: mth Sense Plans Pricing
  plan_count: 0
  slug: mth-sense-plans-pricing
random_paper: 36
score:
  band: minimal
  composite: 5.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 7.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.78
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 5.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/mth-sense/mth-sense-2026-08-07T184420.png
security:
- kind: domain-security
  name: mth Sense Domain Security
  slug: mth-sense-domain-security
  summary_line: TLSv1.3 · DMARC
slug: mth-sense
tags:
- Company
- Advertising
- AdTech
- Programmatic Advertising
- Ad Server
- Yield Optimization
- Header Bidding
- Mobile Advertising
- Publishers
- Data
website: https://mthsense.com/
---
