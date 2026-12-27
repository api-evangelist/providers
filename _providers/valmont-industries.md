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
artifact_total: 5
common:
- group: auth
  href: https://artifacts.apis.io/valmont-industries/security/valmont-industries-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/valmont-industries-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/valmont-industries
- group: company
  title: Website
  type: Website
  url: https://www.valmont.com
- group: company
  title: Valley Irrigation
  type: Website
  url: https://www.valleyirrigation.com
- group: other
  title: Agriculture Division
  type: Product
  url: https://www.valmont.com/agriculture
- group: other
  title: AgSense 365 Platform
  type: Product
  url: https://www.valleyirrigation.com/precision-ag/agsense-365
- group: other
  title: BaseStation3 Remote Control
  type: Product
  url: https://www.valleyirrigation.com/equipment/remote-devices
- group: start
  title: Valley API Portal
  type: Portal
  url: https://apivalley.valmont.com/
- group: other
  title: iOS App
  type: MobileApp
  url: https://apps.apple.com/us/app/valley-basestation3/id840052082
- group: other
  title: Infrastructure Division
  type: Product
  url: https://www.valmont.com/infrastructure
- group: other
  title: Coatings Division
  type: Product
  url: https://www.valmont.com/coatings
- group: company
  title: ''
  type: Blog
  url: https://www.valleyirrigation.com/news
created: '2026-05-03'
description: Valmont Industries is a global leader in producing fabricated metal products, designing and manufacturing engineered support structures for infrastructure (utility poles, lighting, traffic), mechanized irrigation equipment (Valley center pivot systems), and industrial coatings services. Valmont's Valley brand is the world's leading manufacturer of center pivot and linear irrigation systems, with digital platforms including AgSense 365 and BaseStation3 providing remote monitoring and control of irrigation pivots.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/valmont-industries.png
json_schemas:
- name: Valmont Valley Center Pivot
  property_count: 13
  slug: valmont-pivot
json_structures:
- name: Valmont Pivot Structure
  property_count: 0
  slug: valmont-pivot-structure
jsonld:
- class_count: 7
  name: Valmont Industries Context
  property_count: 17
  slug: valmont-industries-context
layout: provider
modified: '2026-05-03'
name: Valmont Industries
nav: Providers
network: true
overview: 'Valmont Industries is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Agriculture, Infrastructure, Irrigation, IoT, and Manufacturing.


  The Valmont Industries catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Valmont Industries'' developer surface includes developer portal, engineering blog, and 10 more developer resources.'
press:
- date: ''
  title: Valmont to Acquire Prospera Technologies, Global Leader ...
  url: https://www.businesswire.com/news/home/20210505005364/en/Valmont-to-Acquire-Prospera-Technologies-Global-Leader-in-Agricultural-Artificial-Intelligence-Machine-Learning
- date: ''
  title: 0001104659-21-063111 | 8-K | iXBRL Viewer | Valmont Industries INC
  url: https://investors.valmont.com/node/9336/ixbrl-viewer
- date: ''
  title: 1 Stock Is Powering the AI Boom and the Next Farm ...
  url: https://finance.yahoo.com/markets/stocks/articles/1-stock-powering-ai-boom-133000573.html
- date: ''
  title: Valmont Industries, Inc.'s Post
  url: https://www.linkedin.com/posts/valmontindustriesinc_valmont-to-acquire-prospera-technologies-activity-6795799294902341632-5fye
- date: ''
  title: Valmont and Prospera Technologies Announce Roadmap ...
  url: https://www.prnewswire.com/news-releases/valmont-and-prospera-technologies-announce-roadmap-to-autonomous-crop-management-technology-through-global-partnership-300797955.html
random_paper: 32
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Valmont Industries — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: valmont-industries-jsonschema-spectral-rules
score:
  band: emerging
  composite: 11.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.23
      facet: regulatory
      mean: 15.1
      score: 6.9
      weight: 0.15
    base: 12.69
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.46
  coverage:
    artifact_dirs: 11
    catalog_earned: 41.3
    catalog_earned_first_party: 0.0
    catalog_gap: 73.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 9.8
    contract_quality: 17.5
    developer_ergonomics: 11.6
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 11.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/valmont-industries/valmont-industries-2026-06-20T200803.png
security:
- kind: domain-security
  name: Valmont Industries Domain Security
  slug: valmont-industries-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: valmont-industries
tags:
- Agriculture
- Infrastructure
- Irrigation
- IoT
- Manufacturing
- Smart Agriculture
- Fortune 1000
website: https://www.valmont.com
---
