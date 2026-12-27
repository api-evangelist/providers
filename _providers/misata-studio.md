---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: three_quarters
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 58.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: Misata Agentic Access
  operation_count: 24
  slug: misata-studio-agentic-access
  summary_line: 24 operations · 8 acting
api_count: 1
apis:
- baseURL: https://api.misata.studio/v1
  baseurl_source: declared
  description: Start, follow, list, cancel and delete datasets.
  name: Misata Datasets API
  slug: misata-studio-datasets-api
artifact_total: 15
asyncapis:
- description: ''
  name: Misata Studio Webhooks
  slug: misata-studio-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/misata-studio/agentic-access/misata-studio-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/misata-studio-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/misata-studio/plans/misata-studio-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/misata-studio-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/misata-studio/rules/misata-studio-rules.yml
  title: ''
  type: Spectral
  url: rules/misata-studio-rules.yml
- group: design
  href: https://artifacts.apis.io/misata-studio/json-ld/misata-studio-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/misata-studio-context.jsonld
- group: design
  href: https://artifacts.apis.io/misata-studio/vocabulary/misata-studio-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/misata-studio-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/misata-studio/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/misata-studio/asyncapi/misata-studio-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/misata-studio-webhooks.yml
- group: design
  href: https://artifacts.apis.io/misata-studio/data-model/misata-studio-data-model.yml
  title: ''
  type: DataModel
  url: data-model/misata-studio-data-model.yml
- group: build
  href: https://artifacts.apis.io/misata-studio/cli/misata-studio-cli.yml
  title: ''
  type: CLI
  url: cli/misata-studio-cli.yml
- group: design
  href: https://artifacts.apis.io/misata-studio/conventions/misata-studio-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/misata-studio-conventions.yml
- group: design
  href: https://artifacts.apis.io/misata-studio/conventions/misata-studio-conventions.yml
  title: ''
  type: Conventions
  url: conventions/misata-studio-conventions.yml
- group: design
  href: https://artifacts.apis.io/misata-studio/errors/misata-studio-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/misata-studio-problem-types.yml
- group: design
  href: https://artifacts.apis.io/misata-studio/conformance/misata-studio-conformance.yml
  title: ''
  type: Conformance
  url: conformance/misata-studio-conformance.yml
- group: agent
  href: https://artifacts.apis.io/misata-studio/llms/misata-studio-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/misata-studio-llms.txt
- group: agent
  href: https://artifacts.apis.io/misata-studio/well-known/misata-studio-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/misata-studio-well-known.yml
- group: other
  href: https://artifacts.apis.io/misata-studio/hosts/misata-studio-hosts.yml
  title: ''
  type: Hosts
  url: hosts/misata-studio-hosts.yml
- group: other
  href: https://artifacts.apis.io/misata-studio/vendors/misata-studio-vendors.yml
  title: ''
  type: Vendors
  url: vendors/misata-studio-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://www.misata.studio/security
- group: company
  title: ''
  type: Newsroom
  url: https://www.misata.studio/press
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.misata.studio/changelog
- group: docs
  title: ''
  type: APIReference
  url: https://www.misata.studio/docs/reference/python-api
- group: start
  title: ''
  type: GettingStarted
  url: https://www.misata.studio/docs/quickstart
- group: auth
  href: https://artifacts.apis.io/misata-studio/authentication/misata-studio-authentication.yml
  title: ''
  type: Authentication
  url: authentication/misata-studio-authentication.yml
- group: auth
  href: https://artifacts.apis.io/misata-studio/security/misata-studio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/misata-studio-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://misata.studio/
- group: docs
  title: ''
  type: Documentation
  url: https://www.misata.studio/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://www.misata.studio/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.misata.studio/blog
- group: operate
  title: ''
  type: Support
  url: https://www.misata.studio/guides
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.misata.studio/privacy
created: '2026-11-18'
description: Misata provides synthetic datasets for demos, analytics, and AI model training. Their platform lets users generate multi‑table, realistic data from a simple business description, supporting use cases such as product demos, dashboard testing, and evaluation of analytics pipelines. Misata offers ready‑made datasets across industries like SaaS, e‑commerce, healthcare, and finance, as well as custom dataset creation on demand. The service includes data export in SQL, Parquet, dbt seeds, and more, with built‑in verification and documentation.
image: https://www.misata.studio/opengraph-image
json_schemas:
- name: DatasetRequest
  property_count: 12
  slug: misata-studio-dataset-request
- name: Dataset
  property_count: 17
  slug: misata-studio-dataset
- name: ExportRequest
  property_count: 4
  slug: misata-studio-export-request
- name: LoadRequest
  property_count: 8
  slug: misata-studio-load-request
- name: RevisionRequest
  property_count: 5
  slug: misata-studio-revision-request
- name: Revision
  property_count: 15
  slug: misata-studio-revision
jsonld:
- class_count: 41
  name: Misata Studio Context
  property_count: 116
  slug: misata-studio-context
layout: provider
modified: '2026-11-18'
name: Misata
nav: Providers
network: true
overview: 'Misata publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Datasets API. Tagged areas include Synthetic Data, Artificial Intelligence, Analytics, Datasets, and Software-as-a-Service.


  The Misata catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Misata''s developer surface includes CLI, changelog, API reference, getting-started guide, authentication, documentation, pricing, and 23 more developer resources.'
plans:
- name: Misata Plans Pricing
  plan_count: 15
  slug: misata-studio-plans-pricing
random_paper: 28
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Misata API Rules
  rule_count: 57
  severity_counts:
    error: 48
    hint: 0
    info: 4
    warn: 5
  slug: misata-studio-rules
score:
  band: developing
  composite: 52.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.6
      facet: regulatory
      mean: 15.1
      score: 19.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.45
  coverage:
    artifact_dirs: 25
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 73.4
    developer_ergonomics: 57.6
    discoverability: 75.0
    operational_transparency: 31.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 52.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Misata Authentication
  slug: misata-studio-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Misata Domain Security
  slug: misata-studio-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: misata-studio-create-and-load-dataset
  slug: misata-studio-create-and-load-dataset
  url: https://artifacts.apis.io/misata-studio/skills/misata-studio-create-and-load-dataset.md
slug: misata-studio
tags:
- Synthetic Data
- Artificial Intelligence
- Analytics
- Datasets
- Software-as-a-Service
website: https://misata.studio/
---
