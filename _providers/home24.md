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
  href: https://artifacts.apis.io/home24/security/home24-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/home24-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/home24/llms/home24-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/home24-llms.txt
- group: company
  title: ''
  type: Website
  url: https://www.home24.de/
- group: company
  title: ''
  type: Blog
  url: https://home24.tech.blog/
- group: company
  title: ''
  type: PartnerProgram
  url: https://www.home24.de/unser-partnerprogramm/
created: '2026-07-17'
description: Home24 is a leading pure-play home & living e-commerce retailer in Continental Europe, founded in Berlin in 2009. It operates across Germany, France, Austria, the Netherlands, Switzerland, Belgium and Italy, selling furniture and home accessories through home24.de and its sister storefronts with a catalog of more than 250,000 products, alongside its own private labels and logistics network. Since April 2023 Home24 SE has been part of the Austrian XXXLutz Group, and it was delisted from the Frankfurt Stock Exchange in September 2023. Home24 publishes no public developer API or OpenAPI definition; its programmatic surfaces are a partner/affiliate marketing program and marketplace seller integrations used to syndicate product-data feeds, plus a public engineering blog. This profile was enriched by the API Evangelist pipeline; the API-artifact facets are not applicable because there is no public API surface to harvest.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/home24.png
layout: provider
modified: '2026-07-19'
name: Home24
nav: Providers
network: true
overview: 'Home24 is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, E-Commerce, Furniture, and Home & Living.


  Home24''s developer surface includes engineering blog and 4 more developer resources.'
random_paper: 7
score:
  band: minimal
  composite: 4.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 6.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.07
  coverage:
    artifact_dirs: 6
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
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 4.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/home24/home24-2026-07-25T221333.png
security:
- kind: domain-security
  name: Home24 Domain Security
  slug: home24-domain-security
  summary_line: TLSv1.3 · DMARC
slug: home24
tags:
- Company
- Consumer
- E-Commerce
- Furniture
- Home & Living
- Retail
- Marketplace
- Germany
website: https://www.home24.de/
---
