---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: platform
    auth_clarity: bearer
    cli: na
    consent_identity: signal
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
  score: 18.8
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Push data to Timeplus via the ingest REST API as documented.
  name: Timeplus Ingest API
  slug: timeplus-ingest-api
- baseURL: https://install.timeplus.com
  baseurl_source: declared
  description: 'Timeplus API as documented publicly: 26 operations. Contract generated from the documentation by API Evangelist (2026-11-16); not the provider''s own document.'
  name: Timeplus API
  slug: timeplus-api
artifact_total: 12
common:
- group: commercial
  href: https://artifacts.apis.io/timeplus/plans/timeplus-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/timeplus-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/timeplus/rules/timeplus-rules.yml
  title: ''
  type: Spectral
  url: rules/timeplus-rules.yml
- group: design
  href: https://artifacts.apis.io/timeplus/json-ld/timeplus-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/timeplus-context.jsonld
- group: design
  href: https://artifacts.apis.io/timeplus/vocabulary/timeplus-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/timeplus-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/timeplus/data-model/timeplus-data-model.yml
  title: ''
  type: DataModel
  url: data-model/timeplus-data-model.yml
- group: design
  href: https://artifacts.apis.io/timeplus/conformance/timeplus-conformance.yml
  title: ''
  type: Conformance
  url: conformance/timeplus-conformance.yml
- group: agent
  href: https://artifacts.apis.io/timeplus/llms/timeplus-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/timeplus-llms.txt
- group: agent
  href: https://artifacts.apis.io/timeplus/well-known/timeplus-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/timeplus-well-known.yml
- group: other
  href: https://artifacts.apis.io/timeplus/hosts/timeplus-hosts.yml
  title: ''
  type: Hosts
  url: hosts/timeplus-hosts.yml
- group: other
  href: https://artifacts.apis.io/timeplus/vendors/timeplus-vendors.yml
  title: ''
  type: Vendors
  url: vendors/timeplus-vendors.yml
- group: build
  href: https://artifacts.apis.io/timeplus/packages/timeplus-packages.yml
  title: ''
  type: SDKs
  url: packages/timeplus-packages.yml
- group: build
  href: https://artifacts.apis.io/timeplus/packages/timeplus-packages.yml
  title: ''
  type: Packages
  url: packages/timeplus-packages.yml
- group: auth
  href: https://artifacts.apis.io/timeplus/security/timeplus-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/timeplus-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://timeplus.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.timeplus.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.timeplus.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.timeplus.com/quickstart
- group: operate
  title: ''
  type: Support
  url: https://www.timeplus.com/contact
- group: company
  title: ''
  type: Blog
  url: https://www.timeplus.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/timeplus-io
- group: commercial
  title: ''
  type: Pricing
  url: https://www.timeplus.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.timeplus.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.timeplus.com/privacy-policy
coverage:
  checked: '2026-11-16'
  detail: Docs are rendered via Docusaurus JavaScript, preventing automated spec discovery.
  evidence:
  - status: 200
    url: https://docs.timeplus.com/ingest-api
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-16'
description: Timeplus provides a unified real‑time data pipeline platform that enables developers and enterprises to ingest, process, and analyze streaming data at scale. The solution supports both self‑hosted and fully‑managed BYOC deployments, offering open‑source components like Proton and enterprise features such as AgentGuard. Timeplus targets use cases including real‑time analytics, telemetry, and AI/ML pipelines, and lists customers like Huatai Securities and Salla.
image: https://static.wixstatic.com/media/3796d3_f29b441198474ccb9f011f0a1f749476%7Emv2.png/v1/fit/w_2500,h_1330,al_c/3796d3_f29b441198474ccb9f011f0a1f749476%7Emv2.png
json_schemas:
- name: PostAppsAppidUpgradeRequest
  property_count: 2
  slug: timeplus-post-apps-appid-upgrade-request
- name: PostAppsInstallRequest
  property_count: 3
  slug: timeplus-post-apps-install-request
- name: PostConnectorsRequest
  property_count: 2
  slug: timeplus-post-connectors-request
- name: PostProtonV1IngestStreamsFooRequest
  property_count: 2
  slug: timeplus-post-proton-v1-ingest-streams-foo-request
- name: PostTenantApiV1Beta2QueriesResponse
  property_count: 2
  slug: timeplus-post-tenant-api-v1-beta2-queries-response
- name: PostWs123456ApiV1Beta2StreamsFooIngestRequest
  property_count: 2
  slug: timeplus-post-ws123456-api-v1-beta2-streams-foo-ingest-request
jsonld:
- class_count: 8
  name: Timeplus Context
  property_count: 10
  slug: timeplus-context
layout: provider
modified: '2026-11-16'
name: Timeplus
nav: Providers
network: true
overview: 'Timeplus is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Real-Time, Data Streaming, Analytics, Open Source, and Enterprise.


  The Timeplus catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Timeplus'' developer surface includes documentation, getting-started guide, support, engineering blog, pricing, and 18 more developer resources.'
plans:
- name: Timeplus Plans Pricing
  plan_count: 1
  slug: timeplus-plans-pricing
random_paper: 3
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: Timeplus API Rules
  rule_count: 45
  severity_counts:
    error: 39
    hint: 0
    info: 5
    warn: 1
  slug: timeplus-rules
score:
  band: thin
  composite: 35.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    base: 35.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.05
  coverage:
    artifact_dirs: 20
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 44.2
    discoverability: 73.2
    operational_transparency: 4.8
  previous_composite: 35.0
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Timeplus Domain Security
  slug: timeplus-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: timeplus
tags:
- Real-Time
- Data Streaming
- Analytics
- Open Source
- Enterprise
website: https://timeplus.com/
---
