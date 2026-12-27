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
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/vulcan-materials/security/vulcan-materials-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/vulcan-materials-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/vulcan-materials/security/vulcan-materials-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vulcan-materials-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/vulcan-materials-company
- group: company
  title: ''
  type: Website
  url: https://www.vulcan-materials.com
- group: company
  title: ''
  type: InvestorRelations
  url: https://ir.vulcanmaterials.com/
- group: other
  title: ''
  type: Sustainability
  url: https://www.vulcan-materials.com/sustainability
- group: company
  title: ''
  type: Careers
  url: https://jobs.vulcanmaterials.com/
- group: operate
  title: ''
  type: PressReleases
  url: https://www.vulcan-materials.com/about/newsroom
- group: design
  href: https://artifacts.apis.io/vulcan-materials/vocabulary/vulcan-materials-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/vulcan-materials-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/vulcan-materials/json-ld/vulcan-materials-context.jsonld
  title: ''
  type: JSONLDContext
  url: json-ld/vulcan-materials-context.jsonld
created: '2026-05-03'
description: Vulcan Materials Company is the nation's largest producer of construction aggregates, primarily crushed stone, sand, and gravel, and a major producer of asphalt mix and ready-mixed concrete. Headquartered in Birmingham, Alabama, Vulcan serves all 50 states and operates over 400 quarries and plants. As a Fortune 500 company, Vulcan serves the construction industry with materials critical for roads, bridges, buildings, and infrastructure. Vulcan does not publish a public developer API ecosystem; their digital operations focus on internal ERP systems, supplier portals, and customer order management platforms.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/vulcan-materials.png
jsonld:
- class_count: 4
  name: Vulcan Materials Context
  property_count: 14
  slug: vulcan-materials-context
layout: provider
modified: '2026-05-03'
name: Vulcan Materials Company
nav: Providers
network: true
overview: 'Vulcan Materials Company is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Aggregates, Construction, Fortune 500, Infrastructure, and Materials.


  The Vulcan Materials Company catalog on APIs.io includes 1 JSON-LD context.'
press:
- date: ''
  title: AI Data Center Buildout In Focus With Major Industry ...
  url: https://www.investors.com/news/data-centers-ai-crh-vulcan-materials-martin-marietta-world-of-concrete/
- date: ''
  title: EPD for Vulcan Materials Corporation
  url: https://www.astm.org/standards-and-solutions/certification/environmental-product-declarations/epd-pcr/epd-for-vulcan-materials-corporation
- date: ''
  title: Vulcan Materials (VMC) Latest News & Stock Updates - Page 1
  url: https://public.com/stocks/vmc/news
- date: ''
  title: VULCAN MATERIALS COMPANY ANNOUNCES CEO ...
  url: https://www.prnewswire.com/news-releases/vulcan-materials-company-announces-ceo-succession-plan-302581504.html
- date: ''
  title: Vulcan Materials 2026 proxy details CEO shift, pay - VMC
  url: https://www.stocktitan.net/sec-filings/VMC/def-14a-vulcan-materials-co-definitive-proxy-statement-4382cb092fff.html
random_paper: 16
score:
  band: emerging
  composite: 11.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.27
      facet: regulatory
      mean: 15.1
      score: 16.9
      weight: 0.15
    base: 11.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.31
  coverage:
    artifact_dirs: 8
    catalog_earned: 39.5
    catalog_earned_first_party: 0.0
    catalog_gap: 75.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 13.6
    contract_quality: 12.7
    developer_ergonomics: 0.0
    discoverability: 50.0
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 11.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/vulcan-materials/vulcan-materials-2026-10-11T193325.png
security:
- kind: domain-security
  name: Vulcan Materials Company Domain Security
  slug: vulcan-materials-domain-security
  summary_line: TLSv1.3
- kind: vulnerability-disclosure
  name: Vulcan Materials Company Vulnerability Disclosure
  slug: vulcan-materials-vulnerability-disclosure
  summary_line: no policy recorded
slug: vulcan-materials
tags:
- Aggregates
- Construction
- Fortune 500
- Infrastructure
- Materials
- Mining
website: https://www.vulcan-materials.com
---
