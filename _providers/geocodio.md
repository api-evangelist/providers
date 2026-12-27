---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 51.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: Geocodio Agentic Access
  operation_count: 17
  slug: geocodio-agentic-access
  summary_line: 17 operations · 7 acting
api_count: 2
apis:
- baseURL: https://api.geocod.io/v1.7
  baseurl_source: declared
  description: Asynchronous spreadsheet geocoding jobs.
  name: Geocodio Lists API
  slug: geocodio-lists-api
- baseURL: https://api.geocod.io/v1.7
  baseurl_source: declared
  description: Calculate distances between one origin and one or more destinations
  name: Geocodio Distance API
  slug: geocodio-distance-api
- baseURL: https://api.geocod.io/v1.7
  baseurl_source: declared
  description: Async distance matrix and one-to-one pairs job management
  name: Geocodio Distance Jobs API
  slug: geocodio-distance-jobs-api
- baseURL: https://api.geocod.io/v1.7
  baseurl_source: declared
  description: Calculate distances between multiple origins and multiple destinations, either as a full matrix or as one-to-one pairs
  name: Geocodio Distance Matrix API
  slug: geocodio-distance-matrix-api
- baseURL: https://api.geocod.io/v1.7
  baseurl_source: declared
  description: Geocode addresses to coordinates
  name: Geocodio Geocode API
  slug: geocodio-geocode-api
- baseURL: https://api.geocod.io/v1.7
  baseurl_source: declared
  description: Reverse geocode coordinates to addresses
  name: Geocodio Reverse API
  slug: geocodio-reverse-api
artifact_total: 37
collections:
- collection_type: open
  name: Geocodio Batch API
  slug: open-geocodio-batch-api
- collection_type: open
  name: Geocodio Batch Forward Geocoding API
  slug: open-geocodio-forward-geocoding-api
- collection_type: open
  name: Geocodio Batch Lists API
  slug: open-geocodio-lists-api
- collection_type: open
  name: Geocodio Batch Reverse Geocoding API
  slug: open-geocodio-reverse-geocoding-api
- collection_type: open
  name: Geocodio API
  slug: open-geocodio
common:
- group: design
  href: https://artifacts.apis.io/geocodio/rules/geocodio-rules.yml
  title: ''
  type: Spectral
  url: rules/geocodio-rules.yml
- group: design
  href: https://artifacts.apis.io/geocodio/json-ld/geocodio-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/geocodio-context.jsonld
- group: design
  href: https://artifacts.apis.io/geocodio/vocabulary/geocodio-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/geocodio-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/geocodio/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/geocodio/data-model/geocodio-data-model.yml
  title: ''
  type: DataModel
  url: data-model/geocodio-data-model.yml
- group: build
  href: https://artifacts.apis.io/geocodio/cli/geocodio-cli.yml
  title: ''
  type: CLI
  url: cli/geocodio-cli.yml
- group: operate
  href: https://artifacts.apis.io/geocodio/changelog/geocodio-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/geocodio-changelog.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.geocod.io/security
- group: design
  href: https://artifacts.apis.io/geocodio/errors/geocodio-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/geocodio-problem-types.yml
- group: design
  href: https://artifacts.apis.io/geocodio/conformance/geocodio-conformance.yml
  title: ''
  type: Conformance
  url: conformance/geocodio-conformance.yml
- group: agent
  href: https://artifacts.apis.io/geocodio/llms/geocodio-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/geocodio-llms.txt
- group: agent
  href: https://artifacts.apis.io/geocodio/mcp/geocodio-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/geocodio-mcp.yml
- group: agent
  href: https://artifacts.apis.io/geocodio/well-known/geocodio-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/geocodio-well-known.yml
- group: other
  href: https://artifacts.apis.io/geocodio/hosts/geocodio-hosts.yml
  title: ''
  type: Hosts
  url: hosts/geocodio-hosts.yml
- group: other
  href: https://artifacts.apis.io/geocodio/vendors/geocodio-vendors.yml
  title: ''
  type: Vendors
  url: vendors/geocodio-vendors.yml
- group: build
  href: https://artifacts.apis.io/geocodio/packages/geocodio-packages.yml
  title: ''
  type: SDKs
  url: packages/geocodio-packages.yml
- group: build
  href: https://artifacts.apis.io/geocodio/packages/geocodio-packages.yml
  title: ''
  type: Packages
  url: packages/geocodio-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.geocod.io/terms-of-use
- group: operate
  title: ''
  type: StatusPage
  url: https://status.geocod.io
- group: auth
  title: ''
  type: Security
  url: https://www.geocod.io/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.geocod.io/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.geocod.io/pricing
- group: start
  title: ''
  type: Login
  url: https://dash.geocod.io/login
- group: start
  title: ''
  type: GettingStarted
  url: https://www.geocod.io/guides/getting-started
- group: other
  href: https://artifacts.apis.io/geocodio/capabilities/geocodio-capability-edges.yml
  title: Geocodio Business Capability Map
  type: CapabilityMap
  url: capabilities/geocodio-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/geocodio/agentic-access/geocodio-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/geocodio-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/geocodio/security/geocodio-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/geocodio-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/geocodio/security/geocodio-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/geocodio-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/geocodio/security/geocodio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/geocodio-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/geocodio/authentication/geocodio-authentication.yml
  title: ''
  type: Authentication
  url: authentication/geocodio-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Geocodio
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/geocodio
- group: company
  title: ''
  type: Website
  url: https://www.geocod.io
- group: docs
  title: ''
  type: Documentation
  url: https://www.geocod.io/docs/
- group: commercial
  href: https://artifacts.apis.io/geocodio/plans/geocodio-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/geocodio-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/geocodio/rate-limits/geocodio-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/geocodio-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/geocodio/finops/geocodio-finops.yml
  title: ''
  type: FinOps
  url: finops/geocodio-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.geocod.io/updates/rss.xml
- group: other
  href: https://artifacts.apis.io/geocodio/compliance/geocodio-compliance.yml
  title: ''
  type: Attestations
  url: compliance/geocodio-compliance.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/geocodio/treehouse
coverage:
  checked: '2026-12-09'
  detail: Documentation is provided as markdown but no OpenAPI or other machine‑readable contract is published.
  evidence:
  - status: 200
    url: https://www.geocod.io/docs/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-06-21'
description: Geocodio is a US and Canada geocoding API that converts addresses to coordinates (forward), coordinates to addresses (reverse), processes batches and spreadsheet lists, and enriches results with appended data such as congressional and state legislative districts, census geographies, ACS demographics, school districts, and timezones. Authentication is via an api_key query parameter and the first 2,500 lookups per day are free.
finops:
- has_sources: true
  method: generated
  name: Geocodio Finops
  primary_unit: ''
  service_category: Maps and Geospatial
  slug: geocodio-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/geocodio.png
json_schemas:
- name: BatchReverseGeocodeResponse
  property_count: 1
  slug: geocodio-batch-reverse-geocode-response
- name: DistanceMatrixJobCollection
  property_count: 4
  slug: geocodio-distance-matrix-job-collection
- name: DistanceMatrixJobCreated
  property_count: 10
  slug: geocodio-distance-matrix-job-created
- name: DistanceMatrixJob
  property_count: 2
  slug: geocodio-distance-matrix-job
- name: DistanceMatrixResponse
  property_count: 2
  slug: geocodio-distance-matrix-response
- name: DistanceResponse
  property_count: 3
  slug: geocodio-distance-response
- name: GeocodeResponse
  property_count: 2
  slug: geocodio-geocode-response
- name: ImportJobCreated
  property_count: 3
  slug: geocodio-import-job-created
- name: ImportJob
  property_count: 7
  slug: geocodio-import-job
- name: ListsCollection
  property_count: 11
  slug: geocodio-lists-collection
- name: ParseResponse
  property_count: 2
  slug: geocodio-parse-response
- name: ReverseGeocodeResponse
  property_count: 2
  slug: geocodio-reverse-geocode-response
- name: Warnings
  property_count: 0
  slug: geocodio-warnings
jsonld:
- class_count: 91
  name: Geocodio Context
  property_count: 236
  slug: geocodio-context
layout: provider
mcp_servers:
- description: Remote MCP server at www.geocod.io over HTTP.
  name: Geocodio MCP Server
  slug: geocodio
modified: '2026-06-21'
name: Geocodio
nav: Providers
network: true
overview: 'Geocodio publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Lists API, Distance API, Distance Jobs API, and 3 more. Tagged areas include Geocoding, Reverse Geocoding, Addresses, Data Append, and Census.


  The Geocodio catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Geocodio''s developer surface includes CLI, changelog, pricing, getting-started guide, authentication, documentation, engineering blog, and 33 more developer resources.'
plans:
- name: Geocodio Plans Pricing
  plan_count: 3
  slug: geocodio-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 4
  name: Geocodio Rate Limits
  slug: geocodio-rate-limits
rules:
- authorship: generated
  effective_rule_count: 109
  extends:
  - spectral:oas
  name: Geocodio API Rules
  rule_count: 68
  severity_counts:
    error: 62
    hint: 0
    info: 2
    warn: 4
  slug: geocodio-rules
score:
  band: strong
  composite: 62.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.89
      facet: regulatory
      mean: 15.1
      score: 34.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 60.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.79
  coverage:
    artifact_dirs: 34
    catalog_earned: 68.8
    catalog_earned_first_party: 0.0
    catalog_gap: 46.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 59.6
    contract_governance: 35.6
    contract_quality: 73.7
    developer_ergonomics: 59.9
    discoverability: 75.0
    operational_transparency: 50.0
  previous_composite: 62.8
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 6
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/geocodio/geocodio-2026-07-25T215651.png
security:
- kind: authentication
  name: Geocodio Authentication
  slug: geocodio-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Geocodio Domain Security
  slug: geocodio-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Geocodio Vulnerability Disclosure
  slug: geocodio-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Geocodio Trust Center
  slug: geocodio-trust-center
  summary_line: SOC 2, HIPAA
skill_count: 2
skills:
- name: geocodio-distance-matrix-fetch
  slug: geocodio-distance-matrix-fetch
  url: https://artifacts.apis.io/geocodio/skills/geocodio-distance-matrix-fetch.md
- name: geocodio-upload-list
  slug: geocodio-upload-list
  url: https://artifacts.apis.io/geocodio/skills/geocodio-upload-list.md
slug: geocodio
tags:
- Geocoding
- Reverse Geocoding
- Addresses
- Data Append
- Census
- Geospatial
website: https://www.geocod.io
---
