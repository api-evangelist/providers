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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 33.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://platform.labric.co
  baseurl_source: declared
  description: Labric API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-20); not the provider's own document.
  name: Labric API
  slug: labric-api
artifact_total: 10
common:
- group: design
  href: https://artifacts.apis.io/labric/rules/labric-rules.yml
  title: ''
  type: Spectral
  url: rules/labric-rules.yml
- group: design
  href: https://artifacts.apis.io/labric/json-ld/labric-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/labric-context.jsonld
- group: design
  href: https://artifacts.apis.io/labric/vocabulary/labric-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/labric-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/labric/data-model/labric-data-model.yml
  title: ''
  type: DataModel
  url: data-model/labric-data-model.yml
- group: design
  href: https://artifacts.apis.io/labric/conformance/labric-conformance.yml
  title: ''
  type: Conformance
  url: conformance/labric-conformance.yml
- group: agent
  href: https://artifacts.apis.io/labric/llms/labric-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/labric-llms.txt
- group: auth
  href: https://artifacts.apis.io/labric/well-known/labric-docs-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/labric-docs-security.txt
- group: agent
  href: https://artifacts.apis.io/labric/well-known/labric-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/labric-well-known.yml
- group: other
  href: https://artifacts.apis.io/labric/hosts/labric-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/labric-hosts.yml
- group: other
  href: https://artifacts.apis.io/labric/vendors/labric-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/labric-vendors.yml
- group: build
  href: https://artifacts.apis.io/labric/packages/labric-packages.yml
  title: ''
  type: SDKs
  url: packages/labric-packages.yml
- group: build
  href: https://artifacts.apis.io/labric/packages/labric-packages.yml
  title: ''
  type: Packages
  url: packages/labric-packages.yml
- group: operate
  title: ''
  type: Support
  url: https://www.labric.co/support
- group: company
  title: ''
  type: Blog
  url: https://www.labric.co/blog
- group: docs
  title: ''
  type: APIReference
  url: https://docs.labric.co/llms.txt
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/labric
- group: auth
  href: https://artifacts.apis.io/labric/security/labric-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/labric-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.labric.co
- group: docs
  title: ''
  type: Documentation
  url: https://docs.labric.co
- group: start
  title: ''
  type: DeveloperPortal
  url: https://platform.labric.co
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.labric.co/legal/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.labric.co/legal/terms-of-service
created: '2026-12-20'
description: Labric provides a data infrastructure platform for research laboratories, automatically capturing instrument data and structuring it into AI‑ready datasets. By eliminating manual data exports and spreadsheets, Labric gives scientists a central source of truth, preserving experimental context and enabling cross‑experiment analysis. The solution serves both academic and enterprise labs, offering customizable ontologies, real‑time data streams, and insights powered by AI to accelerate scientific discovery.
image: https://www.labric.co/images/6984916f0c3d6da80c6bc1d3_4f5c719372e7bb8960e7affa33f8573b_Open-Graph.jpg
json_schemas:
- name: PatchApiV1JobsJobidRequest
  property_count: 16
  slug: labric-patch-api-v1-jobs-jobid-request
- name: PostApiV1DataWriteRequest
  property_count: 6
  slug: labric-post-api-v1-data-write-request
- name: PostApiV1DataWriteResponse
  property_count: 14
  slug: labric-post-api-v1-data-write-response
- name: PostApiV1JobsJobidExecutionsResponse
  property_count: 8
  slug: labric-post-api-v1-jobs-jobid-executions-response
- name: PostApiV1JobsRequest
  property_count: 13
  slug: labric-post-api-v1-jobs-request
- name: PostApiV1JobsResponse
  property_count: 13
  slug: labric-post-api-v1-jobs-response
jsonld:
- class_count: 22
  name: Labric Context
  property_count: 68
  slug: labric-context
layout: provider
modified: '2026-12-20'
name: Labric
nav: Providers
network: true
overview: 'Labric is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Data Infrastructure, Research, Lab Automation, and Artificial Intelligence.


  The Labric catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Labric''s developer surface includes support, engineering blog, API reference, documentation, and 18 more developer resources.'
random_paper: 21
rules:
- authorship: generated
  effective_rule_count: 81
  extends:
  - spectral:oas
  name: Labric API Rules
  rule_count: 40
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 1
  slug: labric-rules
score:
  band: thin
  composite: 33.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.44
      facet: regulatory
      mean: 15.1
      score: 24.7
      weight: 0.15
    base: 31.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.15
  coverage:
    artifact_dirs: 16
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 30.1
    developer_ergonomics: 39.5
    discoverability: 83.9
    operational_transparency: 14.3
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Labric Domain Security
  slug: labric-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: labric
tags:
- Company
- Data Infrastructure
- Research
- Lab Automation
- Artificial Intelligence
website: https://www.labric.co
---
