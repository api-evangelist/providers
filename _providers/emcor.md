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
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/emcor/security/emcor-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/emcor-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/emcor-group-inc
- group: company
  title: Website
  type: Website
  url: https://www.emcorgroup.com/
- group: company
  title: About EMCOR
  type: About
  url: https://www.emcorgroup.com/about/
- group: docs
  title: Services
  type: Documentation
  url: https://www.emcorgroup.com/services/
- group: company
  title: Investor Relations
  type: InvestorRelations
  url: https://investors.emcorgroup.com/
- group: other
  title: Sustainability
  type: Sustainability
  url: https://www.emcorgroup.com/sustainability/
- group: company
  title: Newsroom
  type: News
  url: https://www.emcorgroup.com/news/
- group: company
  title: Careers
  type: Careers
  url: https://www.emcorgroup.com/careers/
- group: operate
  title: Contact
  type: ContactUs
  url: https://www.emcorgroup.com/contact/
- group: agent
  title: ''
  type: LlmsText
  url: https://emcorgroup.com/llms.txt
created: '2026-03-21'
description: EMCOR Group is a Fortune 500 mechanical and electrical construction, energy, and facilities services company headquartered in Norwalk, Connecticut. It operates through three segments, EMCOR Construction Services, EMCOR Building Services, and EMCOR Industrial Services, delivering hyperscale data center construction, hospital support services, energy efficiency programs, and green building solutions. This repository captures the public APIs, developer resources, and machine-readable artifacts associated with EMCOR Group.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/emcor.png
layout: provider
modified: '2026-04-28'
name: EMCOR Group
nav: Providers
network: true
overview: 'EMCOR Group is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Fortune 500, Construction, Facilities Services, Mechanical and Electrical, and Energy Services.


  EMCOR Group''s developer surface includes documentation, product news, and 9 more developer resources.'
press:
- date: ''
  title: 'Emcor Stock: AI Data Center Play Forms New Base And ...'
  url: https://www.investors.com/stock-lists/ibd-big-cap-20/emcor-eme-stock-ai-data-center-play-new-base-breaks-out-early-entry/
- date: ''
  title: How Investors Are Reacting To EMCOR Group (EME) ...
  url: https://finance.yahoo.com/markets/stocks/articles/investors-reacting-emcor-group-eme-070748593.html
- date: ''
  title: This construction and engineering firm is set become a key ...
  url: https://www.valens-research.com/investor-essentials-daily/this-construction-and-engineering-firm-is-set-become-a-key-player-as-hyperscalers-look-to-get-the-most-out-of-their-data-centers/
- date: ''
  title: Is EMCOR Group's AI Data Center Boom Quietly ...
  url: https://simplywall.st/stocks/us/capital-goods/nyse-eme/emcor-group/news/is-emcor-groups-ai-data-center-boom-quietly-reshaping-its-co
- date: ''
  title: Buy Top AI Data Center Stock EME and Hold
  url: https://finance.yahoo.com/news/buy-top-ai-data-center-120000615.html
random_paper: 14
score:
  band: minimal
  composite: 5.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.69
      facet: regulatory
      mean: 13.2
      score: 1.9
      weight: 0.15
    base: 7.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.88
  coverage:
    artifact_dirs: 7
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
    developer_ergonomics: 9.3
    discoverability: 57.1
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 5.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 1.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/emcor/emcor-2026-06-20T180633.png
security:
- kind: domain-security
  name: EMCOR Group Domain Security
  slug: emcor-domain-security
  summary_line: TLSv1.3 · DMARC
slug: emcor
tags:
- Fortune 500
- Construction
- Facilities Services
- Mechanical and Electrical
- Energy Services
website: https://www.emcorgroup.com/
---
