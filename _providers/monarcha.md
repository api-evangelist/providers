---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 17.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: Monarcha Agentic Access
  operation_count: 8
  slug: monarcha-agentic-access
  summary_line: 8 operations · 6 acting
api_count: 1
apis:
- baseURL: https://api.monarcha.ai
  baseurl_source: declared
  description: The Country Border API from Monarcha, for country border.
  name: Monarcha Country Border API
  slug: monarcha-country-border-api
- baseURL: https://api.monarcha.ai
  baseurl_source: declared
  description: The Geocode API from Monarcha, for geocode.
  name: Monarcha Geocode API
  slug: monarcha-geocode-api
- baseURL: https://api.monarcha.ai
  baseurl_source: declared
  description: The Health API from Monarcha, for health.
  name: Monarcha Health API
  slug: monarcha-health-api
- baseURL: https://api.monarcha.ai
  baseurl_source: declared
  description: The Monarcha GIS API API from Monarcha, for monarcha gis api.
  name: Monarcha Monarcha GIS API
  slug: monarcha-monarcha-gis-api-api
- baseURL: https://api.monarcha.ai
  baseurl_source: declared
  description: The Nl Geocode Advanced API from Monarcha, for nl geocode advanced.
  name: Monarcha Nl Geocode Advanced API
  slug: monarcha-nl-geocode-advanced-api
- baseURL: https://api.monarcha.ai
  baseurl_source: declared
  description: The Ocean Border API from Monarcha, for ocean border.
  name: Monarcha Ocean Border API
  slug: monarcha-ocean-border-api
- baseURL: https://api.monarcha.ai
  baseurl_source: declared
  description: The Osm API from Monarcha, for osm.
  name: Monarcha Osm API
  slug: monarcha-osm-api
- baseURL: https://api.monarcha.ai
  baseurl_source: declared
  description: The Water Feature API from Monarcha, for water feature.
  name: Monarcha Water Feature API
  slug: monarcha-water-feature-api
artifact_total: 19
common:
- group: agent
  href: https://artifacts.apis.io/monarcha/agentic-access/monarcha-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/monarcha-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/monarcha/rules/monarcha-rules.yml
  title: ''
  type: Spectral
  url: rules/monarcha-rules.yml
- group: design
  href: https://artifacts.apis.io/monarcha/json-ld/monarcha-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/monarcha-context.jsonld
- group: design
  href: https://artifacts.apis.io/monarcha/vocabulary/monarcha-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/monarcha-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/monarcha/data-model/monarcha-data-model.yml
  title: ''
  type: DataModel
  url: data-model/monarcha-data-model.yml
- group: design
  href: https://artifacts.apis.io/monarcha/errors/monarcha-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/monarcha-problem-types.yml
- group: design
  href: https://artifacts.apis.io/monarcha/conformance/monarcha-conformance.yml
  title: ''
  type: Conformance
  url: conformance/monarcha-conformance.yml
- group: agent
  href: https://artifacts.apis.io/monarcha/llms/monarcha-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/monarcha-llms.txt
- group: other
  href: https://artifacts.apis.io/monarcha/hosts/monarcha-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/monarcha-hosts.yml
- group: other
  href: https://artifacts.apis.io/monarcha/vendors/monarcha-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/monarcha-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://monarcha.ai/azimuth/terms-of-service
- group: operate
  title: ''
  type: StatusPage
  url: https://status.monarcha.ai/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://monarcha.ai/azimuth/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://monarcha.ai/azimuth/blog
- group: auth
  href: https://artifacts.apis.io/monarcha/authentication/monarcha-authentication.yml
  title: ''
  type: Authentication
  url: authentication/monarcha-authentication.yml
- group: auth
  href: https://artifacts.apis.io/monarcha/security/monarcha-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/monarcha-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://monarcha.ai
created: '2026-12-22'
description: Monarcha builds predictive general intelligence for structured enterprise data, helping organizations anticipate fraud, equipment failures, security breaches, and patient risks. By leveraging large tabular models, they aim to provide high‑accuracy predictions with low latency and efficient deployment, empowering teams to act proactively on future outcomes.
json_schemas:
- name: APIResponse
  property_count: 4
  slug: monarcha-apiresponse
- name: CountryBorderRequest
  property_count: 1
  slug: monarcha-country-border-request
- name: GeocodeRequest
  property_count: 1
  slug: monarcha-geocode-request
- name: NLGeocodeRequest
  property_count: 1
  slug: monarcha-nlgeocode-request
- name: OceanBorderRequest
  property_count: 1
  slug: monarcha-ocean-border-request
- name: WaterFeatureRequest
  property_count: 2
  slug: monarcha-water-feature-request
jsonld:
- class_count: 9
  name: Monarcha Context
  property_count: 10
  slug: monarcha-context
layout: provider
modified: '2026-12-22'
name: Monarcha
nav: Providers
network: true
overview: 'Monarcha publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Country Border API, Geocode API, Health API, and 5 more. Tagged areas include Company, Artificial Intelligence, Predictive Analytics, Enterprise Data, and Machine Learning.


  The Monarcha catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Monarcha''s developer surface includes engineering blog, authentication, and 15 more developer resources.'
random_paper: 1
rules:
- authorship: generated
  effective_rule_count: 79
  extends:
  - spectral:oas
  name: Monarcha API Rules
  rule_count: 38
  severity_counts:
    error: 35
    hint: 0
    info: 2
    warn: 1
  slug: monarcha-rules
score:
  band: thin
  composite: 33.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 33.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.35
  coverage:
    artifact_dirs: 19
    catalog_earned: 60.8
    catalog_earned_first_party: 0.0
    catalog_gap: 54.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 63.6
    developer_ergonomics: 14.0
    discoverability: 69.6
    operational_transparency: 14.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Monarcha Authentication
  slug: monarcha-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Monarcha Domain Security
  slug: monarcha-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: monarcha
tags:
- Company
- Artificial Intelligence
- Predictive Analytics
- Enterprise Data
- Machine Learning
website: https://monarcha.ai
---
