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
    operation_distinctiveness: false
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 17.6
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: ElastiFlow provides network observability APIs documented at the ElastiFlow documentation site.
  name: ElastiFlow API
  slug: elastiflow-api-2
- description: ElastiFlow API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-01); not the provider's own document.
  name: ElastiFlow API
  slug: elastiflow-api
artifact_total: 13
common:
- group: design
  href: https://artifacts.apis.io/elastiflow/rules/elastiflow-rules.yml
  title: ''
  type: Spectral
  url: rules/elastiflow-rules.yml
- group: design
  href: https://artifacts.apis.io/elastiflow/json-ld/elastiflow-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/elastiflow-context.jsonld
- group: design
  href: https://artifacts.apis.io/elastiflow/vocabulary/elastiflow-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/elastiflow-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/elastiflow/data-model/elastiflow-data-model.yml
  title: ''
  type: DataModel
  url: data-model/elastiflow-data-model.yml
- group: operate
  href: https://artifacts.apis.io/elastiflow/changelog/elastiflow-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/elastiflow-changelog.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.elastiflow.com/
- group: auth
  href: https://artifacts.apis.io/elastiflow/authentication/elastiflow-authentication.yml
  title: ''
  type: Authentication
  url: authentication/elastiflow-authentication.yml
- group: design
  href: https://artifacts.apis.io/elastiflow/conformance/elastiflow-conformance.yml
  title: ''
  type: Conformance
  url: conformance/elastiflow-conformance.yml
- group: agent
  href: https://artifacts.apis.io/elastiflow/llms/elastiflow-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/elastiflow-llms.txt
- group: agent
  href: https://artifacts.apis.io/elastiflow/well-known/elastiflow-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/elastiflow-well-known.yml
- group: other
  href: https://artifacts.apis.io/elastiflow/hosts/elastiflow-hosts.yml
  title: ''
  type: Hosts
  url: hosts/elastiflow-hosts.yml
- group: other
  href: https://artifacts.apis.io/elastiflow/vendors/elastiflow-vendors.yml
  title: ''
  type: Vendors
  url: vendors/elastiflow-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.elastiflow.com/terms-of-use
- group: auth
  title: ''
  type: Security
  url: https://www.elastiflow.com/blog/category/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.elastiflow.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.elastiflow.com/news
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/elastiflow
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.elastiflow.com/changelog
- group: company
  title: ''
  type: Blog
  url: https://www.elastiflow.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.elastiflow.com/flowcoll/quickstart-guide
- group: docs
  title: ''
  type: Documentation
  url: https://docs.elastiflow.com/
- group: auth
  href: https://artifacts.apis.io/elastiflow/security/elastiflow-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/elastiflow-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/elastiflow/security/elastiflow-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/elastiflow-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.elastiflow.com/
coverage:
  checked: '2026-12-01'
  detail: Documentation is available but no OpenAPI or other machine‑readable contract was found.
  evidence:
  - status: 200
    url: https://docs.elastiflow.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-30'
description: ElastiFlow provides modern network observability and security analytics, delivering real‑time insights into traffic, performance, and threats across complex infrastructures. By integrating NetFlow, IPFIX, sFlow with the Elastic Stack, it offers scalable flow collection, enrichment, and visualization for enterprises seeking deep visibility and rapid incident response.
json_schemas:
- name: PostApiV1EnrichIpaddrUdmV1UdmserviceBatchcreateudmsRequest
  property_count: 1
  slug: elastiflow-post-api-v1-enrich-ipaddr-udm-v1-udmservice-batchcreateudms-request
- name: PostApiV1EnrichIpaddrUdmV1UdmserviceCountudmsResponse
  property_count: 1
  slug: elastiflow-post-api-v1-enrich-ipaddr-udm-v1-udmservice-countudms-response
- name: PostApiV1EnrichIpaddrUdmV1UdmserviceCreateudmRequest
  property_count: 1
  slug: elastiflow-post-api-v1-enrich-ipaddr-udm-v1-udmservice-createudm-request
- name: PostApiV1EnrichIpaddrUdmV1UdmserviceCreateudmResponse
  property_count: 1
  slug: elastiflow-post-api-v1-enrich-ipaddr-udm-v1-udmservice-createudm-response
- name: PostApiV1EnrichIpaddrUdmV1UdmserviceListudmsResponse
  property_count: 1
  slug: elastiflow-post-api-v1-enrich-ipaddr-udm-v1-udmservice-listudms-response
- name: PutSnapshotMyBackupRepositoryRequest
  property_count: 2
  slug: elastiflow-put-snapshot-my-backup-repository-request
jsonld:
- class_count: 19
  name: Elastiflow Context
  property_count: 12
  slug: elastiflow-context
layout: provider
modified: '2026-11-30'
name: ElastiFlow
nav: Providers
network: true
overview: 'ElastiFlow is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Observability, Networks, Security, and Analytics.


  The ElastiFlow catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ElastiFlow''s developer surface includes changelog, authentication, engineering blog, getting-started guide, documentation, and 19 more developer resources.'
random_paper: 2
rules:
- authorship: generated
  effective_rule_count: 79
  extends:
  - spectral:oas
  name: ElastiFlow API Rules
  rule_count: 38
  severity_counts:
    error: 36
    hint: 0
    info: 1
    warn: 1
  slug: elastiflow-rules
score:
  band: thin
  composite: 32.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.88
      facet: regulatory
      mean: 15.1
      score: 27.6
      weight: 0.15
    base: 30.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.82
  coverage:
    artifact_dirs: 20
    catalog_earned: 55.8
    catalog_earned_first_party: 0.0
    catalog_gap: 59.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 22.0
    contract_quality: 26.7
    developer_ergonomics: 34.9
    discoverability: 62.5
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 32.8
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: ElastiFlow Authentication
  slug: elastiflow-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: ElastiFlow Domain Security
  slug: elastiflow-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: ElastiFlow Trust Center
  slug: elastiflow-trust-center
  summary_line: SOC 2
slug: elastiflow
tags:
- Company
- Observability
- Networks
- Security
- Analytics
website: https://www.elastiflow.com/
---
