---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid (free trial) · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: true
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
    event_surface_described: verified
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://iomete.com
  baseurl_source: declared
  description: IOMETE API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-17); not the provider's own document.
  name: IOMETE API
  slug: iomete-api
artifact_total: 9
asyncapis:
- description: ''
  name: Iomete Webhooks
  slug: iomete-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/iomete/plans/iomete-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/iomete-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/iomete/rules/iomete-rules.yml
  title: ''
  type: Spectral
  url: rules/iomete-rules.yml
- group: design
  href: https://artifacts.apis.io/iomete/json-ld/iomete-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/iomete-context.jsonld
- group: design
  href: https://artifacts.apis.io/iomete/vocabulary/iomete-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/iomete-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/iomete/asyncapi/iomete-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/iomete-webhooks.yml
- group: design
  href: https://artifacts.apis.io/iomete/data-model/iomete-data-model.yml
  title: ''
  type: DataModel
  url: data-model/iomete-data-model.yml
- group: operate
  href: https://artifacts.apis.io/iomete/changelog/iomete-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/iomete-changelog.yml
- group: auth
  href: https://artifacts.apis.io/iomete/authentication/iomete-authentication.yml
  title: ''
  type: Authentication
  url: authentication/iomete-authentication.yml
- group: design
  href: https://artifacts.apis.io/iomete/conformance/iomete-conformance.yml
  title: ''
  type: Conformance
  url: conformance/iomete-conformance.yml
- group: agent
  href: https://artifacts.apis.io/iomete/llms/iomete-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/iomete-llms.txt
- group: other
  href: https://artifacts.apis.io/iomete/hosts/iomete-hosts.yml
  title: ''
  type: Hosts
  url: hosts/iomete-hosts.yml
- group: other
  href: https://artifacts.apis.io/iomete/vendors/iomete-vendors.yml
  title: ''
  type: Vendors
  url: vendors/iomete-vendors.yml
- group: operate
  title: ''
  type: Roadmap
  url: https://iomete.com/roadmap
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://iomete.com/policies/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://iomete.com/pricing
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/iomete
- group: operate
  title: ''
  type: ChangeLog
  url: https://iomete.com/resources/deployment/on-prem/release-notes/
- group: company
  title: ''
  type: Blog
  url: https://iomete.com/resources/blog
- group: docs
  title: ''
  type: APIReference
  url: https://iomete.com/resources/reference/sql-quick-start/sql-ddl-examples
- group: start
  title: ''
  type: GettingStarted
  url: https://iomete.com/resources
- group: auth
  href: https://artifacts.apis.io/iomete/security/iomete-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/iomete-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.iomete.com/
coverage:
  checked: '2026-12-17'
  detail: The provider's website and documentation contain no public API specifications or endpoints, and no developer program is advertised.
  evidence:
  - status: 200
    url: https://iomete.com/resources
  reason: no-developer-program
  state: none
created: '2026-12-17'
description: IOMETE provides a sovereign data lakehouse platform that enables organizations to manage, govern, and analyze massive data sets on‑premises, public cloud, or hybrid environments. The self‑hosted solution offers compute, catalog, and governance in a single platform, supporting Apache Iceberg, Spark, Airflow, and integration with BI tools like Tableau and Power BI. It emphasizes data ownership, privacy, and security, allowing customers to retain control over their data while reducing vendor lock‑in and operational costs. IOMETE targets enterprises seeking scalable, secure, and flexible data infrastructure for AI‑driven workloads.
image: https://cdn.prod.website-files.com/6799ec9d00832d1abf08b380/696df3c26df3fbd4f6c8391d_iomete-meta-image.png
json_schemas:
- name: PostDataPlaneNamespaceEventStreamStreamnameIngestRequest
  property_count: 1
  slug: iomete-post-data-plane-namespace-event-stream-streamname-ingest-request
- name: PostDataPlaneNamespaceEventStreamStreamnameIngestResponse
  property_count: 8
  slug: iomete-post-data-plane-namespace-event-stream-streamname-ingest-response
jsonld:
- class_count: 2
  name: Iomete Context
  property_count: 1
  slug: iomete-context
layout: provider
modified: '2026-12-17'
name: IOMETE
nav: Providers
network: true
overview: 'IOMETE is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Data Lakehouse, Sovereign Data, Artificial Intelligence, and Hybrid Deployment.


  The IOMETE catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  IOMETE''s developer surface includes changelog, authentication, pricing, engineering blog, API reference, getting-started guide, and 16 more developer resources.'
plans:
- name: IOMETE Plans Pricing
  plan_count: 4
  slug: iomete-plans-pricing
random_paper: 3
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: IOMETE API Rules
  rule_count: 47
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 5
  slug: iomete-rules
score:
  band: thin
  composite: 36.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.26
      facet: regulatory
      mean: 15.1
      score: 16.8
      weight: 0.15
    base: 36.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.54
  coverage:
    artifact_dirs: 20
    catalog_earned: 68.8
    catalog_earned_first_party: 12.0
    catalog_gap: 46.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 29.0
    developer_ergonomics: 32.6
    discoverability: 73.2
    operational_transparency: 31.0
  previous_composite: 36.5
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
    score: 16.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: IOMETE Authentication
  slug: iomete-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: IOMETE Domain Security
  slug: iomete-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: iomete
tags:
- Company
- Data Lakehouse
- Sovereign Data
- Artificial Intelligence
- Hybrid Deployment
website: https://www.iomete.com/
---
