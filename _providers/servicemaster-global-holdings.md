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
- group: company
  title: ''
  type: Blog
  url: https://www.servicemaster.com/newsroom/
- group: company
  title: ''
  type: BlogRSS
  url: https://www.servicemaster.com/feed/
- group: auth
  href: https://artifacts.apis.io/servicemaster-global-holdings/security/servicemaster-global-holdings-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/servicemaster-global-holdings-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/servicemasterbrands
- group: company
  title: ''
  type: Website
  url: https://www.servicemaster.com/
- group: agent
  href: https://artifacts.apis.io/servicemaster-global-holdings/llms/servicemaster-global-holdings-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/servicemaster-global-holdings-llms.txt
coverage:
  checked: '2026-08-29'
  detail: 'ServiceMaster Global Holdings ceased to exist as a company: it sold ServiceMaster Brands to Roark Capital in October 2020, renamed itself Terminix Global Holdings, and was absorbed by Rentokil Initial in October 2022 — its own registered domain www.servicemaster-global-holdings.com no longer resolves, and the surviving ServiceMaster Brands site publishes only 14 pages with no developer, API or integration page among them.'
  evidence:
  - status: 0
    url: https://www.servicemaster-global-holdings.com
  - status: 200
    url: https://www.servicemaster.com/page-sitemap.xml
  - status: 404
    url: https://www.servicemaster.com/openapi.json
  - status: 404
    url: https://www.servicemaster.com/llms.txt
  - status: 404
    url: https://www.servicemaster.com/.well-known/api-catalog
  - status: 404
    url: https://www.servicemasterclean.com/.well-known/agent-card.json
  - status: 404
    url: https://www.servicemasterrestore.com/openapi.json
  reason: defunct
  state: none
created: '2026-03-24'
description: 'ServiceMaster Global Holdings, Inc. (NYSE: SERV) was the Memphis-based parent company behind Terminix, ServiceMaster Restore, ServiceMaster Clean, Merry Maids, AmeriSpec and Furniture Medic — termite and pest control, disaster restoration, commercial and residential cleaning, home inspection and furniture repair, delivered largely through a franchise network. The company no longer exists under this name. On 1 October 2020 it sold the ServiceMaster Brands franchise business to Roark Capital for $1.553 billion, and later that month renamed itself Terminix Global Holdings, Inc., changing its NYSE ticker to TMX. Rentokil Initial plc completed its acquisition of Terminix Global Holdings in October 2022, absorbing the remaining pest-control business. The ServiceMaster brand itself continues under the independent, Roark-owned ServiceMaster Brands at servicemaster.com. Neither the historic holding company nor its successors publish a public developer program, API documentation, or
  a machine-readable contract of any kind.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/servicemaster-global-holdings.png
layout: provider
modified: '2026-10-06'
name: ServiceMaster Global Holdings
nav: Providers
network: true
overview: 'ServiceMaster Global Holdings is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Fortune 1000, Home Services, Pest Control, Facilities Management, and Disaster Restoration.


  ServiceMaster Global Holdings'' developer surface includes engineering blog and 5 more developer resources.'
press:
- date: ''
  title: ServiceMaster Invests in Salesforce, Differentiates Itself to ...
  url: https://news.terminix.com/press-releases/press-release-details/2018/ServiceMaster-Invests-in-Salesforce-Differentiates-Itself-to-Deliver-Exceptional-Customer-Experiences/default.aspx
- date: ''
  title: Janitorial Services Market Set to Witness Massive Growth
  url: https://www.openpr.com/news/4297892/janitorial-services-market-set-to-witness-massive-growth
- date: ''
  title: Led by 10% year-over-year revenue growth in its Terminix ...
  url: https://www.facebook.com/DailyMemphian/posts/led-by-10-year-over-year-revenue-growth-in-its-terminix-pest-control-business-se/2321945131356511/
- date: ''
  title: XBRL Viewer
  url: https://www.sec.gov/ix?doc=/Archives/edgar/data/1428875/000110465920101633/tm2029976-1_8k.htm
- date: ''
  title: 'Shareholder Alert: Robbins LLP Announces It Is Investigating ...'
  url: https://www.businesswire.com/news/home/20200611005774/en/Shareholder-Alert-Robbins-LLP-Announces-It-Is-Investigating-ServiceMaster-Global-Holdings-Inc.-SERV-for-Misleading-Shareholders
random_paper: 16
score:
  band: minimal
  composite: 3.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 5.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.18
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
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 3.2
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
screenshot: https://apis.io/screenshots/servicemaster-global-holdings/servicemaster-global-holdings-2026-10-11T125734.png
security:
- kind: domain-security
  name: ServiceMaster Global Holdings Domain Security
  slug: servicemaster-global-holdings-domain-security
  summary_line: TLSv1.3 · DMARC
slug: servicemaster-global-holdings
tags:
- Fortune 1000
- Home Services
- Pest Control
- Facilities Management
- Disaster Restoration
- Cleaning Services
- Franchising
- Acquired
website: https://www.servicemaster.com/
---
