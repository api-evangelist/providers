---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: REST APIs for the Carbon Black Cloud platform — Endpoint Standard, Enterprise EDR, Audit and Remediation (live query), and Workload/Container protection. Authentication uses an API Id/Secret pair in a
  name: Carbon Black Cloud Platform API
  slug: carbon-black-cloud-platform-api
- baseURL: https://defense.conferdeploy.net
  baseurl_source: declared
  description: 'Carbon Black API as documented publicly: 293 operations. Contract generated from the documentation by API Evangelist (2026-11-25); not the provider''s own document.'
  name: Carbon Black API
  slug: carbon-black-api
artifact_total: 14
common:
- group: other
  href: https://artifacts.apis.io/carbon-black/capabilities/carbon-black-capability-edges.yml
  title: Carbon Black Business Capability Map
  type: CapabilityMap
  url: capabilities/carbon-black-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/carbon-black/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/carbon-black/rate-limits/carbon-black-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/carbon-black-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/carbon-black/rules/carbon-black-rules.yml
  title: ''
  type: Spectral
  url: rules/carbon-black-rules.yml
- group: design
  href: https://artifacts.apis.io/carbon-black/json-ld/carbon-black-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/carbon-black-context.jsonld
- group: design
  href: https://artifacts.apis.io/carbon-black/vocabulary/carbon-black-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/carbon-black-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/carbon-black/data-model/carbon-black-data-model.yml
  title: ''
  type: DataModel
  url: data-model/carbon-black-data-model.yml
- group: design
  href: https://artifacts.apis.io/carbon-black/conventions/carbon-black-conventions.yml
  title: ''
  type: Conventions
  url: conventions/carbon-black-conventions.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://developer.carbonblack.com/reference/carbon-black-cloud/api-migration
- group: design
  href: https://artifacts.apis.io/carbon-black/lifecycle/carbon-black-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/carbon-black-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/carbon-black/conformance/carbon-black-conformance.yml
  title: ''
  type: Conformance
  url: conformance/carbon-black-conformance.yml
- group: other
  href: https://artifacts.apis.io/carbon-black/hosts/carbon-black-hosts.yml
  title: ''
  type: Hosts
  url: hosts/carbon-black-hosts.yml
- group: build
  href: https://artifacts.apis.io/carbon-black/integrations/carbon-black-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/carbon-black-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/carbon-black/vendors/carbon-black-vendors.yml
  title: ''
  type: Vendors
  url: vendors/carbon-black-vendors.yml
- group: other
  title: VMware
  type: ParentCompany
  url: https://apis.io/providers/vmware/
- group: auth
  href: https://artifacts.apis.io/carbon-black/security/carbon-black-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/carbon-black-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://developer.carbonblack.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.carbonblack.com/reference/carbon-black-cloud/
- group: docs
  title: ''
  type: APIReference
  url: https://developer.carbonblack.com/reference/carbon-black-cloud/platform-apis/
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.carbonblack.com/reference/carbon-black-cloud/authentication/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/carbonblack
- group: commercial
  title: ''
  type: TermsOfService
  url: https://developer.carbonblack.com/terms
- group: operate
  title: ''
  type: Roadmap
  url: https://trello.com/b/URJZ5Pn5
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/carbon-black
- group: operate
  title: ''
  type: Support
  url: https://community.broadcom.com/symantecenterprise
- group: build
  href: https://artifacts.apis.io/carbon-black/packages/carbon-black-packages.yml
  title: ''
  type: SDKs
  url: packages/carbon-black-packages.yml
- group: build
  href: https://artifacts.apis.io/carbon-black/packages/carbon-black-packages.yml
  title: ''
  type: Packages
  url: packages/carbon-black-packages.yml
- group: auth
  href: https://artifacts.apis.io/carbon-black/authentication/carbon-black-authentication.yml
  title: ''
  type: Authentication
  url: authentication/carbon-black-authentication.yml
- group: other
  title: Confer Technologies
  type: Subsidiary
  url: https://apis.io/providers/confer/
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 403
    url: https://api.trello.com/mcp
  - status: 200
    url: https://developer.carbonblack.com/
  reason: partner-login
  state: gated
created: '2026-07-17'
description: Carbon Black is an endpoint security company, now part of Broadcom (formerly VMware Carbon Black), whose cloud-native platform delivers next-generation antivirus, endpoint detection and response (EDR), threat hunting, live query, and application control. The Carbon Black Cloud platform spans Endpoint Standard, Enterprise EDR, Audit and Remediation, and Workload/Container protection, alongside the on-premises Carbon Black EDR and App Control products. Its developer network at developer.carbonblack.com publishes REST APIs, a Python SDK, and integration guides for security operations, threat intelligence, and automated remediation. APIs authenticate with an API Id/Secret pair passed in an X-Auth-Token header against region-specific Carbon Black Cloud hostnames.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/carbon-black.png
json_schemas:
- name: GetLivequeryV1OrgsAbcd1234RunsRunidResponse
  property_count: 31
  slug: carbon-black-get-livequery-v1-orgs-abcd1234-runs-runid-response
- name: GetSensorUpdateServiceV3OrgsAbcd1234JobsD90Fd23A35874A309D25
  property_count: 19
  slug: carbon-black-get-sensor-update-service-v3-orgs-abcd1234-jobs-d90-fd23-a35874-a309-d25
- name: PostLivequeryV1OrgsAbcd1234RunsSearchResponse
  property_count: 3
  slug: carbon-black-post-livequery-v1-orgs-abcd1234-runs-search-response
- name: PostLivequeryV1OrgsAbcd1234Runs796G7Bqc6Pprul4G6Xitlfljmpbf55
  property_count: 3
  slug: carbon-black-post-livequery-v1-orgs-abcd1234-runs796-g7-bqc6-pprul4-g6-xitlfljmpbf55
- name: PostSensorUpdateServiceV3OrgsAbcd1234JobsResponse
  property_count: 19
  slug: carbon-black-post-sensor-update-service-v3-orgs-abcd1234-jobs-response
- name: PutLivequeryV1OrgsAbcd1234RunsYmbvji8Yrtfvh756Eppimd6Ob0Jusj2
  property_count: 31
  slug: carbon-black-put-livequery-v1-orgs-abcd1234-runs-ymbvji8-yrtfvh756-eppimd6-ob0-jusj2
jsonld:
- class_count: 120
  name: Carbon Black Context
  property_count: 185
  slug: carbon-black-context
layout: provider
modified: '2026-08-21'
name: Carbon Black
nav: Providers
network: true
overview: 'Carbon Black is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Security, Endpoint Security, Endpoint Detection and Response, and Threat Detection.


  The Carbon Black catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Carbon Black''s developer surface includes documentation, API reference, getting-started guide, support, authentication, and 24 more developer resources.'
random_paper: 23
rate_limits:
- limit_count: 1
  name: Carbon Black Rate Limits
  slug: carbon-black-rate-limits
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: Carbon Black API Rules
  rule_count: 45
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 6
  slug: carbon-black-rules
score:
  band: thin
  composite: 33.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.31
      facet: regulatory
      mean: 15.1
      score: 17.2
      weight: 0.15
    base: 33.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.65
  coverage:
    artifact_dirs: 27
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 22.0
    contract_quality: 30.1
    developer_ergonomics: 50.6
    discoverability: 73.2
    operational_transparency: 31.0
  previous_composite: 33.7
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/carbon-black/carbon-black-2026-07-25T204503.png
security:
- kind: authentication
  name: Carbon Black Authentication
  slug: carbon-black-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Carbon Black Domain Security
  slug: carbon-black-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: carbon-black-triage-alert
  slug: carbon-black-triage-alert
  url: https://artifacts.apis.io/carbon-black/skills/carbon-black-triage-alert.md
slug: carbon-black
tags:
- Company
- Security
- Endpoint Security
- Endpoint Detection and Response
- Threat Detection
- Cybersecurity
- Cloud Security
website: https://developer.carbonblack.com/
---
