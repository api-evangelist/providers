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
artifact_total: 10
common:
- group: other
  title: Southern Company
  type: ParentCompany
  url: https://apis.io/providers/southern-company/
- group: auth
  href: https://artifacts.apis.io/agl-resources/security/agl-resources-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/agl-resources-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/agl-resources
- group: company
  title: ''
  type: Website
  url: https://www.southerncompanygas.com/
- group: company
  title: ''
  type: Website
  url: https://www.atlantagaslight.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.southerncompany.com/terms-and-conditions.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.southerncompany.com/privacy-statement.html
- group: company
  title: ''
  type: Blog
  url: https://www.southerncompanygas.com/news.html
- group: agent
  href: https://artifacts.apis.io/agl-resources/llms/agl-resources-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/agl-resources-llms.txt
coverage:
  checked: '2026-08-30'
  detail: AGL Resources ceased to exist as an operating brand when Southern Company acquired it in 2016 and renamed it Southern Company Gas — the legacy corporate domain www.aglresources.com now redirects to www.southerncompanygas.com, and that successor site is a consumer/corporate information site whose full sitemap contains no developer, API or documentation section, with /developers returning 404 and every /.well-known/ path on southerncompanygas.com, atlantagaslight.com and the parent southerncompany.com returning 404.
  evidence:
  - status: 200
    url: https://www.aglresources.com/
  - status: 404
    url: https://www.southerncompanygas.com/developers
  - status: 404
    url: https://www.southerncompanygas.com/.well-known/api-catalog
  - status: 404
    url: https://www.southerncompanygas.com/openapi.json
  - status: 404
    url: https://www.atlantagaslight.com/.well-known/agent-card.json
  - status: 200
    url: https://www.southerncompanygas.com/sitemap.xml
  reason: defunct
  state: none
created: '2026-04-19'
description: AGL Resources was an energy services holding company headquartered in Atlanta, Georgia, whose principal business was the distribution of natural gas to residential, commercial, and industrial customers. In 2016, AGL Resources was acquired by Southern Company and renamed Southern Company Gas, becoming the nation's largest natural gas-only distribution company. The company distributes natural gas through subsidiaries including Atlanta Gas Light, Chattanooga Gas, Nicor Gas, and Virginia Natural Gas. AGL Resources / Southern Company Gas does not offer a public developer API; utility data access is available through third-party data aggregators and community-built integrations.
features:
- description: Distribution of natural gas to over 1.6 million residential, commercial, and industrial customers in Georgia and other states.
  name: Natural Gas Distribution
- description: Competitive retail natural gas services through brands including SouthStar Energy Services and Georgia Natural Gas.
  name: Energy Marketing Services
- description: Midstream pipeline investments and operations supporting natural gas transport and delivery.
  name: Pipeline Infrastructure
- description: Clean energy initiatives and net-zero goals including hydrogen blending and renewable natural gas programs.
  name: Sustainability Programs
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/agl-resources.png
integrations:
- description: Third-party utility data aggregation platform enabling programmatic access to AGL/Southern Company Gas usage data with customer consent.
  name: UtilityAPI
- description: Customer account portal for usage monitoring, billing, and payment management.
  name: Southern Company Online Account
layout: provider
modified: '2026-08-30'
name: AGL Resources
nav: Providers
network: true
overview: 'AGL Resources is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Energy, Natural Gas, Utilities, Energy Distribution, and Georgia.


  AGL Resources'' developer surface includes engineering blog and 8 more developer resources.'
press:
- date: ''
  title: Southern Company (SO) and the New Energy Tsunami
  url: https://markets.financialcontent.com/stocks/article/finterra-2026-2-19-the-ai-utility-southern-company-so-and-the-new-energy-tsunami
- date: ''
  title: 'Forbes Earnings Preview: AGL Resources Inc.'
  url: https://www.forbes.com/sites/narrativescience/2013/02/03/forbes-earnings-preview-agl-resources-inc/
- date: ''
  title: Southern Company and AGL Resources complete merger, ...
  url: https://www.prnewswire.com/news-releases/southern-company-and-agl-resources-complete-merger-create-a-leading-us-energy-company-300293200.html
- date: ''
  title: Power demand is skyrocketing from AI, electrification and ...
  url: https://www.facebook.com/WilliamsEnergyCo/posts/power-demand-is-skyrocketing-from-ai-electrification-and-industrial-reshoring-bu/904918505241219/
- date: ''
  title: Southern Company--AGL Resources combination ...
  url: https://www.prnewswire.com/news-releases/southern-company--agl-resources-combination-enhances-customer-focused-business-model-300132249.html
random_paper: 20
score:
  band: minimal
  composite: 8.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.61
      facet: regulatory
      mean: 13.2
      score: 9.1
      weight: 0.15
    base: 9.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.79
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 8.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 9.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/agl-resources/agl-resources-2026-06-20T170314.png
security:
- kind: domain-security
  name: AGL Resources Domain Security
  slug: agl-resources-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: agl-resources
tags:
- Energy
- Natural Gas
- Utilities
- Energy Distribution
- Georgia
- Fortune 500
use_cases:
- description: Customers manage natural gas accounts, usage, and billing through online portals and mobile apps.
  name: Residential Energy Management
- description: Large commercial and industrial customers access competitive natural gas supply and usage reporting.
  name: Commercial and Industrial Supply
- description: Utility data aggregators (such as UtilityAPI) can provide programmatic access to usage data with customer consent.
  name: Third-Party Data Aggregation
website: https://www.southerncompanygas.com/
---
