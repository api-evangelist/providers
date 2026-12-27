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
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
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
  score: 14.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://doc.fedml.ai
  baseurl_source: declared
  description: TensorOpera AI API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-01); not the provider's own document.
  name: TensorOpera AI API
  slug: fedml-api
artifact_total: 5
common:
- group: design
  href: https://artifacts.apis.io/fedml/rules/fedml-rules.yml
  title: ''
  type: Spectral
  url: rules/fedml-rules.yml
- group: design
  href: https://artifacts.apis.io/fedml/json-ld/fedml-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/fedml-context.jsonld
- group: design
  href: https://artifacts.apis.io/fedml/vocabulary/fedml-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/fedml-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/fedml/data-model/fedml-data-model.yml
  title: ''
  type: DataModel
  url: data-model/fedml-data-model.yml
- group: design
  href: https://artifacts.apis.io/fedml/conformance/fedml-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fedml-conformance.yml
- group: other
  href: https://artifacts.apis.io/fedml/hosts/fedml-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fedml-hosts.yml
- group: build
  href: https://artifacts.apis.io/fedml/packages/fedml-packages.yml
  title: ''
  type: SDKs
  url: packages/fedml-packages.yml
- group: build
  href: https://artifacts.apis.io/fedml/packages/fedml-packages.yml
  title: ''
  type: Packages
  url: packages/fedml-packages.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.tensoropera.ai/deploy/quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://doc.fedml.ai/
- group: auth
  href: https://artifacts.apis.io/fedml/security/fedml-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fedml-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fedml.ai/
coverage:
  checked: '2026-12-01'
  detail: Documentation at https://doc.fedml.ai/ provides no machine‑readable API contract.
  evidence:
  - status: 200
    url: https://doc.fedml.ai/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-01'
description: TensorOpera AI (formerly FedML) provides a production‑grade AI platform for federated learning, large‑scale model training, and AI agent services. It enables developers to run secure, privacy‑preserving training on smartphones, edge devices, and multi‑cloud environments, and offers managed LLM serving, monetization, and compute resources. The company focuses on scalable, economical AI solutions for enterprises and researchers.
image: https://fedml.ai/resource/img/logo_256.png
json_schemas:
- name: PostFedmlAiFedmlBlobMasterPythonExamplesDeployStableDiffusio
  property_count: 2
  slug: fedml-post-fedml-ai-fedml-blob-master-python-examples-deploy-stable-diffusio
jsonld:
- class_count: 1
  name: Fedml Context
  property_count: 2
  slug: fedml-context
layout: provider
modified: '2026-12-01'
name: TensorOpera AI
nav: Providers
network: true
overview: 'TensorOpera AI is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Federated Learning, Machine Learning, Cloud, and Platform.


  The TensorOpera AI catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  TensorOpera AI''s developer surface includes getting-started guide, documentation, and 10 more developer resources.'
random_paper: 0
rules:
- authorship: generated
  effective_rule_count: 69
  extends:
  - spectral:oas
  name: TensorOpera AI API Rules
  rule_count: 28
  severity_counts:
    error: 26
    hint: 0
    info: 1
    warn: 1
  slug: fedml-rules
score:
  band: emerging
  composite: 18.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.31
      facet: regulatory
      mean: 15.1
      score: 6.4
      weight: 0.15
    base: 19.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.5
  coverage:
    artifact_dirs: 15
    catalog_earned: 53.2
    catalog_earned_first_party: 0.0
    catalog_gap: 61.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 22.0
    contract_quality: 19.9
    developer_ergonomics: 27.9
    discoverability: 66.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.5
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: TensorOpera AI Domain Security
  slug: fedml-domain-security
  summary_line: TLSv1.3 · HSTS
slug: fedml
tags:
- Artificial Intelligence
- Federated Learning
- Machine Learning
- Cloud
- Platform
website: https://fedml.ai/
---
