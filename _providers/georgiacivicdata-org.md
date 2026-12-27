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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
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
  score: 23.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Georgia Civic Data Agentic Access
  operation_count: 30
  slug: georgiacivicdata-org-agentic-access
  summary_line: 30 operations · 3 acting
api_count: 1
apis:
- baseURL: https://georgiacivicdata.org
  baseurl_source: declared
  description: Every dataset through one set of routes keyed by its bare name (`/api/v1/datasets/{name}/rows`, `/values`, `/aggregate`, `/download`). Each categorical column is a filter; the dataset's schema lists t
  name: Georgia Civic Data Datasets API
  slug: georgiacivicdata-org-datasets-api
- baseURL: https://georgiacivicdata.org
  baseurl_source: declared
  description: The datatalk API from Georgia Civic Data — 4 operation(s) for datatalk.
  name: Georgia Civic Data Datatalk API
  slug: georgiacivicdata-org-datatalk-api
- baseURL: https://georgiacivicdata.org
  baseurl_source: declared
  description: Shared lookup tables (districts, schools, counties, tracts, block groups, demographics) joined into dataset rows on their natural keys.
  name: Georgia Civic Data Dimensions API
  slug: georgiacivicdata-org-dimensions-api
- baseURL: https://georgiacivicdata.org
  baseurl_source: declared
  description: Search the catalog, and resolve a place or group name to the code the data uses.
  name: Georgia Civic Data Discovery API
  slug: georgiacivicdata-org-discovery-api
- baseURL: https://georgiacivicdata.org
  baseurl_source: declared
  description: 'The geometry datasets: school attendance zones and school district boundaries (GeoJSON, shapefile, GeoParquet).'
  name: Georgia Civic Data Geometry API
  slug: georgiacivicdata-org-geometry-api
- baseURL: https://georgiacivicdata.org
  baseurl_source: declared
  description: A point, address or census tract to the keys every dataset filters on (county, tract, block group, school district) and its school attendance zones.
  name: Georgia Civic Data Locate API
  slug: georgiacivicdata-org-locate-api
- baseURL: https://georgiacivicdata.org
  baseurl_source: declared
  description: 'Discovery + health: the dataset catalog, each dataset''s schema, ODCS contract and OpenAPI document, and the liveness probe.'
  name: Georgia Civic Data Meta API
  slug: georgiacivicdata-org-meta-api
artifact_total: 15
common:
- group: other
  href: https://artifacts.apis.io/georgiacivicdata-org/capabilities/georgiacivicdata-org-capability-edges.yml
  title: Georgia Civic Data Business Capability Map
  type: CapabilityMap
  url: capabilities/georgiacivicdata-org-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/georgiacivicdata-org/agentic-access/georgiacivicdata-org-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/georgiacivicdata-org-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/georgiacivicdata-org/rules/georgiacivicdata-org-rules.yml
  title: ''
  type: Spectral
  url: rules/georgiacivicdata-org-rules.yml
- group: design
  href: https://artifacts.apis.io/georgiacivicdata-org/json-ld/georgiacivicdata-org-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/georgiacivicdata-org-context.jsonld
- group: design
  href: https://artifacts.apis.io/georgiacivicdata-org/vocabulary/georgiacivicdata-org-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/georgiacivicdata-org-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/georgiacivicdata-org/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/georgiacivicdata-org/data-model/georgiacivicdata-org-data-model.yml
  title: ''
  type: DataModel
  url: data-model/georgiacivicdata-org-data-model.yml
- group: design
  href: https://artifacts.apis.io/georgiacivicdata-org/conventions/georgiacivicdata-org-conventions.yml
  title: ''
  type: Conventions
  url: conventions/georgiacivicdata-org-conventions.yml
- group: design
  href: https://artifacts.apis.io/georgiacivicdata-org/errors/georgiacivicdata-org-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/georgiacivicdata-org-problem-types.yml
- group: design
  href: https://artifacts.apis.io/georgiacivicdata-org/conformance/georgiacivicdata-org-conformance.yml
  title: ''
  type: Conformance
  url: conformance/georgiacivicdata-org-conformance.yml
- group: agent
  href: https://artifacts.apis.io/georgiacivicdata-org/llms/georgiacivicdata-org-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/georgiacivicdata-org-llms.txt
- group: other
  href: https://artifacts.apis.io/georgiacivicdata-org/hosts/georgiacivicdata-org-hosts.yml
  title: ''
  type: Hosts
  url: hosts/georgiacivicdata-org-hosts.yml
- group: other
  href: https://artifacts.apis.io/georgiacivicdata-org/vendors/georgiacivicdata-org-vendors.yml
  title: ''
  type: Vendors
  url: vendors/georgiacivicdata-org-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://georgiacivicdata.org/terms
- group: operate
  title: ''
  type: Support
  url: https://georgiacivicdata.org/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://georgiacivicdata.org/privacy
- group: docs
  title: ''
  type: APIReference
  url: https://georgiacivicdata.org/api
- group: auth
  href: https://artifacts.apis.io/georgiacivicdata-org/security/georgiacivicdata-org-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/georgiacivicdata-org-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://georgiacivicdata.org/
created: '2026-11-09'
description: Georgia Civic Data aggregates, cleans, and standardizes structured public data about Georgia, then serves it through Data Explorer, Data Talk, an API, and an MCP server. The organization provides free, cleaned public data about Georgia schools, communities, and immigration, enabling users to build charts, ask questions in plain language, or use the API and MCP server for deeper integration.
image: https://georgiacivicdata.org/og-card?v=4
json_schemas:
- name: CreateSessionBody
  property_count: 2
  slug: georgiacivicdata-org-create-session-body
- name: LookupBody
  property_count: 6
  slug: georgiacivicdata-org-lookup-body
- name: MessageBody
  property_count: 1
  slug: georgiacivicdata-org-message-body
jsonld:
- class_count: 7
  name: Georgiacivicdata Org Context
  property_count: 16
  slug: georgiacivicdata-org-context
layout: provider
modified: '2026-11-09'
name: Georgia Civic Data
nav: Providers
network: true
overview: 'Georgia Civic Data publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Datasets API, Datatalk API, Dimensions API, and 4 more. Tagged areas include Data, Public Data, Georgia, and MCP.


  The Georgia Civic Data catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Georgia Civic Data''s developer surface includes support, API reference, and 17 more developer resources.'
random_paper: 3
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Georgia Civic Data API Rules
  rule_count: 57
  severity_counts:
    error: 51
    hint: 0
    info: 3
    warn: 3
  slug: georgiacivicdata-org-rules
score:
  band: thin
  composite: 32.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.15
      facet: regulatory
      mean: 13.3
      score: 14.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 33.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.47
  coverage:
    artifact_dirs: 23
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 67.9
    developer_ergonomics: 17.9
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 32.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/georgiacivicdata-org/georgiacivicdata-org-2026-12-08T211816.png
security:
- kind: domain-security
  name: Georgia Civic Data Domain Security
  slug: georgiacivicdata-org-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: getting-started
  slug: georgiacivicdata-org-getting_started
  url: https://artifacts.apis.io/georgiacivicdata-org/skills/georgiacivicdata-org-getting_started.md
slug: georgiacivicdata-org
tags:
- Data
- Public Data
- Georgia
- MCP
website: https://georgiacivicdata.org/
---
