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
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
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
  score: 21.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Feast API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-01); not the provider's own document.
  name: Feast API
  slug: feast-api
artifact_total: 9
common:
- group: other
  href: https://artifacts.apis.io/feast/capabilities/feast-capability-edges.yml
  title: Feast Business Capability Map
  type: CapabilityMap
  url: capabilities/feast-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/feast/rules/feast-rules.yml
  title: ''
  type: Spectral
  url: rules/feast-rules.yml
- group: design
  href: https://artifacts.apis.io/feast/json-ld/feast-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/feast-context.jsonld
- group: design
  href: https://artifacts.apis.io/feast/vocabulary/feast-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/feast-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/feast/data-model/feast-data-model.yml
  title: ''
  type: DataModel
  url: data-model/feast-data-model.yml
- group: build
  href: https://artifacts.apis.io/feast/cli/feast-cli.yml
  title: ''
  type: CLI
  url: cli/feast-cli.yml
- group: auth
  href: https://artifacts.apis.io/feast/authentication/feast-authentication.yml
  title: ''
  type: Authentication
  url: authentication/feast-authentication.yml
- group: design
  href: https://artifacts.apis.io/feast/conformance/feast-conformance.yml
  title: ''
  type: Conformance
  url: conformance/feast-conformance.yml
- group: agent
  href: https://artifacts.apis.io/feast/llms/feast-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/feast-llms.txt
- group: agent
  href: https://artifacts.apis.io/feast/well-known/feast-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/feast-well-known.yml
- group: other
  href: https://artifacts.apis.io/feast/hosts/feast-hosts.yml
  title: ''
  type: Hosts
  url: hosts/feast-hosts.yml
- group: other
  href: https://artifacts.apis.io/feast/vendors/feast-vendors.yml
  title: ''
  type: Vendors
  url: vendors/feast-vendors.yml
- group: build
  href: https://artifacts.apis.io/feast/packages/feast-packages.yml
  title: ''
  type: SDKs
  url: packages/feast-packages.yml
- group: build
  href: https://artifacts.apis.io/feast/packages/feast-packages.yml
  title: ''
  type: Packages
  url: packages/feast-packages.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/feast-dev/feast/releases
- group: company
  title: ''
  type: Blog
  url: https://feast.dev/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.feast.dev/master/getting-started/quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://docs.feast.dev/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.feast.dev/reference/dqm
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/forgeglobal
- group: auth
  href: https://artifacts.apis.io/feast/security/feast-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/feast-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://feast.dev/
coverage:
  checked: '2026-12-01'
  detail: Documentation pages are rendered via JavaScript and no machine‑readable OpenAPI, AsyncAPI, GraphQL, gRPC or WSDL contracts could be discovered.
  evidence:
  - status: 200
    url: https://docs.feast.dev/
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-01'
description: Feast provides an open source feature store that supplies structured data to machine learning and large language model applications for training and inference. It supports use cases such as real‑time recommendations, fraud detection, risk scoring, and customer segmentation, and integrates with offline and online data stores.
image: https://feast.dev/wp-content/uploads/2023/01/feast-og@2x.png
json_schemas:
- name: GetFeaturesResponse
  property_count: 2
  slug: feast-get-features-response
- name: GetMasterReferenceRegistriesGcsMdResponse
  property_count: 1
  slug: feast-get-master-reference-registries-gcs-md-response
- name: PostGetOnlineFeaturesRequest
  property_count: 2
  slug: feast-post-get-online-features-request
- name: PostGetOnlineFeaturesResponse
  property_count: 2
  slug: feast-post-get-online-features-response
jsonld:
- class_count: 4
  name: Feast Context
  property_count: 3
  slug: feast-context
layout: provider
modified: '2026-12-01'
name: Feast
nav: Providers
network: true
overview: 'Feast is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Feature Store, Machine Learning, Real‑Time Recommendations, Fraud Prevention, and Risk Scoring.


  The Feast catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Feast''s developer surface includes CLI, authentication, changelog, engineering blog, getting-started guide, documentation, and 16 more developer resources.'
random_paper: 11
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: Feast API Rules
  rule_count: 45
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 3
  slug: feast-rules
score:
  band: thin
  composite: 28.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.69
      facet: regulatory
      mean: 15.1
      score: 10.5
      weight: 0.15
    base: 29.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.55
  coverage:
    artifact_dirs: 22
    catalog_earned: 51.8
    catalog_earned_first_party: 0.0
    catalog_gap: 63.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 22.4
    developer_ergonomics: 60.5
    discoverability: 64.3
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 28.6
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
    score: 10.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Feast Authentication
  slug: feast-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Feast Domain Security
  slug: feast-domain-security
  summary_line: TLSv1.3 · HSTS
slug: feast
tags:
- Feature Store
- Machine Learning
- Real‑Time Recommendations
- Fraud Prevention
- Risk Scoring
- Customer Segmentation
website: https://feast.dev/
---
