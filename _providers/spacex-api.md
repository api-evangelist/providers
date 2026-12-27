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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: SpaceX API Agentic Access
  operation_count: 26
  slug: spacex-api-agentic-access
  summary_line: 26 operations
api_count: 1
apis:
- baseURL: https://api.spacexdata.com/v5
  baseurl_source: declared
  description: SpaceX Dragon capsule data
  name: SpaceX API Capsules API
  slug: spacex-api-capsules-api
- baseURL: https://api.spacexdata.com/v5
  baseurl_source: declared
  description: SpaceX first stage booster core data
  name: SpaceX API Cores API
  slug: spacex-api-cores-api
- baseURL: https://api.spacexdata.com/v5
  baseurl_source: declared
  description: SpaceX astronaut crew data
  name: SpaceX API Crew API
  slug: spacex-api-crew-api
- baseURL: https://api.spacexdata.com/v5
  baseurl_source: declared
  description: SpaceX landing pad data
  name: SpaceX API Landing Pads API
  slug: spacex-api-landing-pads-api
- baseURL: https://api.spacexdata.com/v5
  baseurl_source: declared
  description: SpaceX mission launch data
  name: SpaceX API Launches API
  slug: spacex-api-launches-api
- baseURL: https://api.spacexdata.com/v5
  baseurl_source: declared
  description: SpaceX launch site data
  name: SpaceX API Launchpads API
  slug: spacex-api-launchpads-api
- baseURL: https://api.spacexdata.com/v5
  baseurl_source: declared
  description: SpaceX payload data
  name: SpaceX API Payloads API
  slug: spacex-api-payloads-api
- baseURL: https://api.spacexdata.com/v5
  baseurl_source: declared
  description: SpaceX Roadster tracking data
  name: SpaceX API Roadster API
  slug: spacex-api-roadster-api
- baseURL: https://api.spacexdata.com/v5
  baseurl_source: declared
  description: SpaceX rocket vehicle data
  name: SpaceX API Rockets API
  slug: spacex-api-rockets-api
- baseURL: https://api.spacexdata.com/v5
  baseurl_source: declared
  description: SpaceX fleet ship data
  name: SpaceX API Ships API
  slug: spacex-api-ships-api
- baseURL: https://api.spacexdata.com/v5
  baseurl_source: declared
  description: SpaceX Starlink satellite data
  name: SpaceX API Starlink API
  slug: spacex-api-starlink-api
artifact_total: 35
collections:
- collection_type: open
  name: SpaceX Capsules API
  slug: open-spacex-api-capsules-api
- collection_type: open
  name: SpaceX Capsules Cores API
  slug: open-spacex-api-cores-api
- collection_type: open
  name: SpaceX Capsules Crew API
  slug: open-spacex-api-crew-api
- collection_type: open
  name: SpaceX Capsules Landing Pads API
  slug: open-spacex-api-landing-pads-api
- collection_type: open
  name: SpaceX Capsules Launches API
  slug: open-spacex-api-launches-api
- collection_type: open
  name: SpaceX Capsules Launchpads API
  slug: open-spacex-api-launchpads-api
- collection_type: open
  name: SpaceX Capsules Payloads API
  slug: open-spacex-api-payloads-api
- collection_type: open
  name: SpaceX Capsules Roadster API
  slug: open-spacex-api-roadster-api
- collection_type: open
  name: SpaceX Capsules Rockets API
  slug: open-spacex-api-rockets-api
- collection_type: open
  name: SpaceX Capsules Ships API
  slug: open-spacex-api-ships-api
- collection_type: open
  name: SpaceX Capsules Starlink API
  slug: open-spacex-api-starlink-api
- collection_type: open
  name: SpaceX API
  slug: open-spacex-api
common:
- group: design
  href: https://artifacts.apis.io/spacex-api/rules/spacex-api-rules.yml
  title: ''
  type: Spectral
  url: rules/spacex-api-rules.yml
- group: design
  href: https://artifacts.apis.io/spacex-api/rules/spacex-api-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/spacex-api-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/spacex-api/json-ld/spacex-api-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/spacex-api-context.jsonld
- group: design
  href: https://artifacts.apis.io/spacex-api/vocabulary/spacex-api-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/spacex-api-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/spacex-api/data-model/spacex-api-data-model.yml
  title: ''
  type: DataModel
  url: data-model/spacex-api-data-model.yml
- group: auth
  href: https://artifacts.apis.io/spacex-api/security/spacex-api-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/spacex-api-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/spacex-api/errors/spacex-api-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/spacex-api-problem-types.yml
- group: design
  href: https://artifacts.apis.io/spacex-api/conformance/spacex-api-conformance.yml
  title: ''
  type: Conformance
  url: conformance/spacex-api-conformance.yml
- group: auth
  href: https://artifacts.apis.io/spacex-api/well-known/spacex-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/spacex-api-security.txt
- group: agent
  href: https://artifacts.apis.io/spacex-api/well-known/spacex-api-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/spacex-api-well-known.yml
- group: other
  href: https://artifacts.apis.io/spacex-api/hosts/spacex-api-hosts.yml
  title: ''
  type: Hosts
  url: hosts/spacex-api-hosts.yml
- group: build
  href: https://artifacts.apis.io/spacex-api/integrations/spacex-api-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/spacex-api-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/spacex-api/vendors/spacex-api-vendors.yml
  title: ''
  type: Vendors
  url: vendors/spacex-api-vendors.yml
- group: build
  href: https://artifacts.apis.io/spacex-api/packages/spacex-api-packages.yml
  title: ''
  type: SDKs
  url: packages/spacex-api-packages.yml
- group: build
  href: https://artifacts.apis.io/spacex-api/packages/spacex-api-packages.yml
  title: ''
  type: Packages
  url: packages/spacex-api-packages.yml
- group: start
  title: ''
  type: Login
  url: https://auth.spacex.com/login/auth?authRequestID=AoMXzU0curx3LY6nQAzDXyfBeaHQ5bC_qxP1kG8cjmbInlcWNja2SxivRvjYuz9psEU8SOb9SkOLRJimtyO0WOTlEyXme9JUz5-DFYyiWm0JHrnKmlF_oLG31q48ri9VGTLTaDl7trFpFrkxoVPFSX_SWXO75mEKPOroMzhcPWlieiwfx4ZIlhU42iS57XhBouXBURZ3szn1HIdsQUOGEmi58DdZv-jFteew1p7LONW0C2e0dv_GsUYgaoF89n63msv4jfHSzEmdtT2xZwKcfdNf6rhbLv-JIdlx01aBHI6IuKD-4yM-P6wxs8cI7L8itoC4YgOG8n3DQEnrtYpkMdBmMrHAKCLKXmIJVePi4t5m52tSrb3ixg_Ur9ObUCUGO7oU2gDnZbq2VXn259QsYLBlwCS-YM8MaV9a0CdFG-Yzgl-e7qctqDxVpdFaQVuJlWdHrEsgwWvBCAc29xN66pntbA5gZwMR37DsjFCGlpLBxMZGF4hzYK8nD3CdmNOv31aYO29Rj8aYNfqdGWv5QdmfTVijfDdFHcVIlr2PDJUrMM5H-VGsX36gsvdLdjDy_AzJ-MlqueJAQLmZ_c_GA2oBC85piqS3on7Ugdk2b6oyQRk8HSdtmFTxYaX023o_VmwoWQ8KWxNW81_gfeCBw15AWB5W1caPzuibSqHQXjltdnl_3vAxQS380Dg8HuihP1Wyto0xC6b3oWYbVHrlkMN-U7Ok8YK0DBPSqZUFFtqxXvag5Q8TiwhqVtw6Bk9-nEScS4AJ7kmboJuttPpZIc1dt6NO9UZ50PiQnpyh0JyVfiU09iHHijWIo7qjIS3LG2sgehKkDg9oVdmIMdEWw9aJsUd9rZWAR3ctFec0GNCuhL8a9lcielHEFgpCFVE4UxVnNx1vC4vXKxaOM37ul2zxL3urU5LgL0s61n4Y34okQx3Xe7q5py8lfNYnrR8sRKykOk0nFcobob7GrmaZfvA-YRUP8WmCZsqQLlzbPkX9P16ahLibm4NvgMHRjR4Vf4jtaokEWO8Trw%3D%3D&authType=oidc&clientId=d447e5c6-1498-444e-b1ed-a5c39007c38d&login_hint=&skipDiscoverablePrompt=1
- group: commercial
  href: https://artifacts.apis.io/spacex-api/plans/spacex-api-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/spacex-api-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/spacex-api/rate-limits/spacex-api-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/spacex-api-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/spacex-api/finops/spacex-api-finops.yml
  title: ''
  type: FinOps
  url: finops/spacex-api-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.spacex.com/blog/
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/r-spacex/SpaceX-API/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/r-spacex/SpaceX-API/releases
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/r-spacex/SpaceX-API/blob/master/LICENSE
- group: agent
  href: https://artifacts.apis.io/spacex-api/agentic-access/spacex-api-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/spacex-api-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/spacex-api/security/spacex-api-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/spacex-api-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/spacex-api/security/spacex-api-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/spacex-api-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/spacex
- group: company
  title: ''
  type: Website
  url: https://www.spacex.com
- group: build
  title: ''
  type: GitHub
  url: https://github.com/r-spacex/SpaceX-API
- group: commercial
  href: https://artifacts.apis.io/spacex-api/terms/spacex-api-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/spacex-api-terms-of-service.yml
- group: commercial
  href: https://artifacts.apis.io/spacex-api/data-license/spacex-api-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/spacex-api-data-license.yml
created: '2024-11-07'
description: The SpaceX API is an open-source REST API that delivers extensive, publicly available data on SpaceX’s spaceflight activities. It covers a wide range of resources including missions, rockets, Dragon capsules, first‑stage cores, crew members, launch and landing pads, payloads, and the growing Starlink satellite constellation. The API provides endpoints for historical launches as well as upcoming missions, offering real‑time telemetry and detailed vehicle specifications. All data is freely accessible without authentication, enabling developers, researchers, and enthusiasts to build applications, visualizations, and analyses of SpaceX’s operations and achievements.
examples:
- key_count: 4
  name: SpaceX API List Launches Example
  slug: spacex-api-list-launches-example
finops:
- has_sources: false
  method: generated
  name: SpaceX API Finops
  primary_unit: request
  service_category: API
  slug: spacex-api-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/spacex-api.png
json_schemas:
- name: SpaceX Launch
  property_count: 23
  slug: spacex-api-launch
json_structures:
- name: SpaceX API Launch Structure
  property_count: 0
  slug: spacex-api-launch-structure
jsonld:
- class_count: 17
  name: Spacex Api Context
  property_count: 15
  slug: spacex-api-context
layout: provider
modified: '2026-10-06'
name: SpaceX API
nav: Providers
network: true
overview: 'SpaceX API publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Capsules API, Cores API, Crew API, and 8 more. Tagged areas include Space, Aerospace, Launches, SpaceX, and Rockets.


  The SpaceX API catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  SpaceX API''s developer surface includes engineering blog, GitHub presence, and 29 more developer resources.'
plans:
- name: SpaceX API Plans Pricing
  plan_count: 3
  slug: spacex-api-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 5
  name: SpaceX API Rate Limits
  slug: spacex-api-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: SpaceX API — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: spacex-api-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 8
  extends: []
  name: SpaceX API API Rules
  rule_count: 8
  severity_counts:
    error: 1
    hint: 0
    info: 3
    warn: 4
  slug: spacex-api-rules
score:
  band: thin
  composite: 37.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.43
      facet: regulatory
      mean: 15.1
      score: 24.6
      weight: 0.15
    - against: base
      contribution: -1.22
      facet: open_source
      score: 25.0
      weight: 0.1
    base: 37.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.45
  coverage:
    artifact_dirs: 30
    catalog_earned: 67.2
    catalog_earned_first_party: 0.0
    catalog_gap: 47.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 28.0
    contract_quality: 60.1
    developer_ergonomics: 9.3
    discoverability: 76.8
    operational_transparency: 35.7
  open_source:
    applies: true
    score: 25.0
  previous_composite: 37.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 11
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/spacex-api/spacex-api-2026-06-20T194252.png
security:
- kind: domain-security
  name: SpaceX API Domain Security
  slug: spacex-api-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: SpaceX API Vulnerability Disclosure
  slug: spacex-api-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: spacex-api
tags:
- Space
- Aerospace
- Launches
- SpaceX
- Rockets
- Satellite
website: https://www.spacex.com
---
