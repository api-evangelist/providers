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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 15.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.redu.cloud
  baseurl_source: declared
  description: 'redu.cloud API as documented publicly: 32 operations. Contract generated from the documentation by API Evangelist (2026-11-23); not the provider''s own document.'
  name: redu.cloud API
  slug: redu-cloud-api
artifact_total: 14
common:
- group: other
  href: https://artifacts.apis.io/redu-cloud/capabilities/redu-cloud-capability-edges.yml
  title: redu.cloud Business Capability Map
  type: CapabilityMap
  url: capabilities/redu-cloud-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/redu-cloud/plans/redu-cloud-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/redu-cloud-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/redu-cloud/rules/redu-cloud-rules.yml
  title: ''
  type: Spectral
  url: rules/redu-cloud-rules.yml
- group: design
  href: https://artifacts.apis.io/redu-cloud/json-ld/redu-cloud-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/redu-cloud-context.jsonld
- group: design
  href: https://artifacts.apis.io/redu-cloud/vocabulary/redu-cloud-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/redu-cloud-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/redu-cloud/data-model/redu-cloud-data-model.yml
  title: ''
  type: DataModel
  url: data-model/redu-cloud-data-model.yml
- group: auth
  href: https://artifacts.apis.io/redu-cloud/authentication/redu-cloud-authentication.yml
  title: ''
  type: Authentication
  url: authentication/redu-cloud-authentication.yml
- group: design
  href: https://artifacts.apis.io/redu-cloud/conformance/redu-cloud-conformance.yml
  title: ''
  type: Conformance
  url: conformance/redu-cloud-conformance.yml
- group: agent
  href: https://artifacts.apis.io/redu-cloud/llms/redu-cloud-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/redu-cloud-llms.txt
- group: other
  href: https://artifacts.apis.io/redu-cloud/hosts/redu-cloud-hosts.yml
  title: ''
  type: Hosts
  url: hosts/redu-cloud-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://redu.cloud/terms
- group: auth
  title: ''
  type: Security
  url: https://redu.cloud/security
- group: company
  title: ''
  type: Blog
  url: https://redu.cloud/blog
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.redu.cloud\\\
- group: auth
  href: https://artifacts.apis.io/redu-cloud/security/redu-cloud-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/redu-cloud-trust-center.yml
- group: docs
  title: ''
  type: Documentation
  url: https://docs.redu.cloud
- group: commercial
  title: ''
  type: Pricing
  url: https://redu.cloud/pricing
- group: start
  title: ''
  type: GettingStarted
  url: https://redu.cloud/ai
- group: other
  title: ''
  type: Deploys
  url: https://redu.cloud/deploys
- group: auth
  href: https://artifacts.apis.io/redu-cloud/security/redu-cloud-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/redu-cloud-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/redu-cloud/security/redu-cloud-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/redu-cloud-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://redu.cloud/
coverage:
  checked: '2026-11-23'
  detail: API documentation pages return HTML shells and no machine‑readable OpenAPI spec was found.
  evidence:
  - status: 200
    url: https://api.redu.cloud/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-22'
description: redu.cloud offers an agent-native cloud platform that runs machines at agent speed, providing rapid deployment, scaling, and configuration through agents. It emphasizes fast, cost‑effective cloud operations, AI‑driven MCP integration, and a focus on reliability and safety for developers building and managing infrastructure.
image: https://redu.cloud/og-home-2026-11.png
json_schemas:
- name: GetV1DatabasesResponse
  property_count: 10
  slug: redu-cloud-get-v1-databases-response
- name: PostV1ClickhouseRequest
  property_count: 9
  slug: redu-cloud-post-v1-clickhouse-request
- name: PostV1ClustersFromInstanceRequest
  property_count: 11
  slug: redu-cloud-post-v1-clusters-from-instance-request
- name: PostV1DatabasesRequest
  property_count: 12
  slug: redu-cloud-post-v1-databases-request
- name: PostV1RedisRequest
  property_count: 7
  slug: redu-cloud-post-v1-redis-request
- name: PutV1SecurityGroupsIdResponse
  property_count: 4
  slug: redu-cloud-put-v1-security-groups-id-response
jsonld:
- class_count: 31
  name: Redu Cloud Context
  property_count: 41
  slug: redu-cloud-context
layout: provider
modified: '2026-11-22'
name: redu.cloud
nav: Providers
network: true
overview: 'redu.cloud is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Cloud, Agents, Deployment, Infrastructure, and Artificial Intelligence.


  The redu.cloud catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  redu.cloud''s developer surface includes authentication, engineering blog, documentation, pricing, getting-started guide, and 17 more developer resources.'
plans:
- name: redu.cloud Plans Pricing
  plan_count: 9
  slug: redu-cloud-plans-pricing
random_paper: 12
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: redu.cloud API Rules
  rule_count: 46
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 1
  slug: redu-cloud-rules
score:
  band: thin
  composite: 38.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.19
      facet: regulatory
      mean: 15.1
      score: 29.7
      weight: 0.15
    base: 36.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.59
  coverage:
    artifact_dirs: 21
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 22.0
    contract_quality: 30.1
    developer_ergonomics: 39.5
    discoverability: 73.2
    operational_transparency: 9.5
  previous_composite: 38.6
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 4
      marker_coverage: 100.0
      total: 4
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: redu.cloud Authentication
  slug: redu-cloud-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: redu.cloud Domain Security
  slug: redu-cloud-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: redu.cloud Vulnerability Disclosure
  slug: redu-cloud-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: redu.cloud Trust Center
  slug: redu-cloud-trust-center
  summary_line: trust center published
slug: redu-cloud
tags:
- Cloud
- Agents
- Deployment
- Infrastructure
- Artificial Intelligence
website: https://redu.cloud/
---
