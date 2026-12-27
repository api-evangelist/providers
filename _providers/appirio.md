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
- group: company
  title: ''
  type: Blog
  url: https://www.wipro.com/engineering/
- group: auth
  href: https://artifacts.apis.io/appirio/security/appirio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/appirio-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.wipro.com/
- group: company
  title: ''
  type: Newsroom
  url: https://www.wipro.com/newsroom/press-releases/2016/wipro-to-acquire-appirio--a-global-cloud-services-company/
created: '2026-07-17'
description: 'Appirio is a global cloud services and consulting company founded in 2006 and headquartered in Indianapolis, acquired by Wipro for USD 500 million in 2016 and now operating as "Appirio, a Wipro company." Appirio is a strategic implementation partner for Salesforce, Workday, Google, and Amazon, helping over 3,000 enterprises across healthcare and life sciences, banking, higher education, manufacturing, and retail adopt cloud-based solutions. Its services span Salesforce ecosystem consulting, CRM and platform implementation, cloud application development, and digital transformation. Appirio is a consulting and systems-integration firm rather than an API producer: it does not publish a public developer program, OpenAPI definitions, SDKs, or a developer portal, so this profile carries company identity only and no API artifacts.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/appirio.png
layout: provider
modified: '2026-10-06'
name: Appirio
nav: Providers
network: true
overview: 'Appirio is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cloud Services, Consulting, Systems Integration, and Salesforce.


  Appirio''s developer surface includes engineering blog and 3 more developer resources.'
random_paper: 36
score:
  band: minimal
  composite: 3.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 5.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.69
  coverage:
    artifact_dirs: 5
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
    discoverability: 50.0
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 3.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/appirio/appirio-2026-07-25T200739.png
security:
- kind: domain-security
  name: Appirio Domain Security
  slug: appirio-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: appirio
tags:
- Company
- Cloud Services
- Consulting
- Systems Integration
- Salesforce
- Workday
- Digital Transformation
website: https://www.wipro.com/
---
