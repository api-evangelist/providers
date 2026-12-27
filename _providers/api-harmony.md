---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API Harmony was an intelligent API matchmaking service that used graph technology and machine learning to search public APIs, reveal relationships between them, make recommendations, and identify gaps
  name: API Harmony Service
  slug: api-harmony-service
artifact_total: 16
common:
- group: auth
  href: https://artifacts.apis.io/api-harmony/security/api-harmony-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/api-harmony-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/api-harmony/llms/api-harmony-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/api-harmony-llms.txt
- group: other
  href: https://artifacts.apis.io/api-harmony/hosts/api-harmony-hosts.yml
  title: ''
  type: Hosts
  url: hosts/api-harmony-hosts.yml
- group: other
  href: https://artifacts.apis.io/api-harmony/vendors/api-harmony-vendors.yml
  title: ''
  type: Vendors
  url: vendors/api-harmony-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.ibm.com/search?q=getting%20started
- group: commercial
  href: https://artifacts.apis.io/api-harmony/plans/api-harmony-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/api-harmony-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/api-harmony/rate-limits/api-harmony-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/api-harmony-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/api-harmony/finops/api-harmony-finops.yml
  title: ''
  type: FinOps
  url: finops/api-harmony-finops.yml
- group: other
  title: Ibm
  type: ParentCompany
  url: https://apis.io/providers/ibm/
- group: auth
  href: https://artifacts.apis.io/api-harmony/security/api-harmony-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/api-harmony-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/api-harmony/security/api-harmony-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/api-harmony-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://developer.ibm.com/apiharmony/
- group: other
  title: ''
  type: Research
  url: https://research.ibm.com/publications/api-harmony-graph-based-search-and-selection-of-apis-in-the-cloud
- group: other
  title: ''
  type: Article
  url: https://www.linuxjournal.com/node/1338947
coverage:
  checked: '2026-11-25'
  detail: 'IBM Research API Harmony is discontinued: its developer.ibm.com product page returns 404 and its Bluemix host apiharmony-open.mybluemix.net no longer resolves (Bluemix retired).'
  evidence:
  - status: 404
    url: https://developer.ibm.com/api/view/apiharmony-prod:apih-product:title-API_Harmony
  - status: 404
    url: https://developer.ibm.com/apiharmony/
  - status: 0
    url: https://apiharmony-open.mybluemix.net/public
  reason: defunct
  state: none
created: '2026-03-26'
description: API Harmony was an API discovery and recommendation tool from IBM Research that used graph-based search, machine learning, and cognitive technologies to help developers find, compare, and select compatible APIs. It was offered as a cloud service on IBM Bluemix and has since been discontinued.
features:
- description: Graph-based search across public APIs to reveal relationships and connections between services.
  name: API Graph Search
- description: Machine learning-powered recommendations for compatible APIs based on developer intent and context.
  name: API Recommendation
- description: Tooling to help developers compose multiple APIs into unified applications.
  name: API Composition Support
- description: Unified catalog and discovery interface for cloud-hosted and public APIs.
  name: API Discovery
- description: Tools for API providers to publish and promote their APIs to the ecosystem.
  name: API Publishing
- description: Identifies gaps in the API ecosystem where no existing API satisfies a developer need.
  name: Gap Identification
finops:
- has_sources: false
  method: generated
  name: API Harmony Finops
  primary_unit: request
  service_category: API
  slug: api-harmony-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/api-harmony.png
layout: provider
modified: '2026-08-21'
name: API Harmony
nav: Providers
network: true
overview: 'API Harmony is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include API Aggregation, API Discovery, API Recommendation, Graph Technology, and IBM.


  API Harmony''s developer surface includes getting-started guide and 13 more developer resources.'
plans:
- name: API Harmony Plans Pricing
  plan_count: 3
  slug: api-harmony-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 5
  name: API Harmony Rate Limits
  slug: api-harmony-rate-limits
score:
  band: emerging
  composite: 11.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.25
      facet: regulatory
      mean: 15.1
      score: 13.4
      weight: 0.15
    base: 12.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.95
  coverage:
    artifact_dirs: 14
    catalog_earned: 38.0
    catalog_earned_first_party: 0.0
    catalog_gap: 77.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 64.3
    operational_transparency: 16.7
  previous_composite: 11.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/api-harmony/api-harmony-2026-06-20T172217.png
security:
- kind: domain-security
  name: API Harmony Domain Security
  slug: api-harmony-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: API Harmony Vulnerability Disclosure
  slug: api-harmony-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
slug: api-harmony
tags:
- API Aggregation
- API Discovery
- API Recommendation
- Graph Technology
- IBM
- Machine Learning
use_cases:
- description: Help developers find the right APIs for cloud-based application development on IBM Bluemix.
  name: Cloud API Discovery
- description: Identify which APIs can be combined for a given use case without conflicts or duplication.
  name: API Compatibility Analysis
- description: API providers could publish and promote their services to the broader developer ecosystem.
  name: API Portfolio Management
- description: Support microservices architectures by identifying optimal third-party API combinations.
  name: Microservices Integration
website: https://developer.ibm.com/apiharmony/
---
