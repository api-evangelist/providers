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
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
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
  score: 28.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 55
  human_in_the_loop: 2
  name: Freesolo Agentic Access
  operation_count: 70
  slug: freesolo-agentic-access
  summary_line: 70 operations · 55 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.freesolo.co
  baseurl_source: declared
  description: The auth API from Freesolo, for auth.
  name: Freesolo Auth API
  slug: freesolo-auth-api
- baseURL: https://api.freesolo.co
  baseurl_source: declared
  description: The billing API from Freesolo, for billing.
  name: Freesolo Billing API
  slug: freesolo-billing-api
- baseURL: https://api.freesolo.co
  baseurl_source: declared
  description: The evals API from Freesolo, for evals.
  name: Freesolo Evals API
  slug: freesolo-evals-api
- baseURL: https://api.freesolo.co
  baseurl_source: declared
  description: The flash API from Freesolo, for flash.
  name: Freesolo Flash API
  slug: freesolo-flash-api
- baseURL: https://api.freesolo.co
  baseurl_source: declared
  description: The projects API from Freesolo, for projects.
  name: Freesolo Projects API
  slug: freesolo-projects-api
- baseURL: https://api.freesolo.co
  baseurl_source: declared
  description: The recording-proxy API from Freesolo, for recording-proxy.
  name: Freesolo Recording Proxy API
  slug: freesolo-recording-proxy-api
- baseURL: https://api.freesolo.co
  baseurl_source: declared
  description: The runs API from Freesolo, for runs.
  name: Freesolo Runs API
  slug: freesolo-runs-api
- baseURL: https://api.freesolo.co
  baseurl_source: declared
  description: The runs-internal API from Freesolo, for runs-internal.
  name: Freesolo Runs Internal API
  slug: freesolo-runs-internal-api
- baseURL: https://api.freesolo.co
  baseurl_source: declared
  description: The serving API from Freesolo, for serving.
  name: Freesolo Serving API
  slug: freesolo-serving-api
- baseURL: https://api.freesolo.co
  baseurl_source: declared
  description: The system API from Freesolo, for system.
  name: Freesolo System API
  slug: freesolo-system-api
- baseURL: https://api.freesolo.co
  baseurl_source: declared
  description: The trace-scores API from Freesolo, for trace-scores.
  name: Freesolo Trace Scores API
  slug: freesolo-trace-scores-api
- baseURL: https://api.freesolo.co
  baseurl_source: declared
  description: The traces API from Freesolo, for traces.
  name: Freesolo Traces API
  slug: freesolo-traces-api
- baseURL: https://api.freesolo.co
  baseurl_source: declared
  description: The training API from Freesolo, for training.
  name: Freesolo Training API
  slug: freesolo-training-api
- baseURL: https://api.freesolo.co
  baseurl_source: declared
  description: The training-internal API from Freesolo, for training-internal.
  name: Freesolo Training Internal API
  slug: freesolo-training-internal-api
artifact_total: 24
common:
- group: agent
  href: https://artifacts.apis.io/freesolo/agentic-access/freesolo-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/freesolo-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/freesolo/rules/freesolo-rules.yml
  title: ''
  type: Spectral
  url: rules/freesolo-rules.yml
- group: design
  href: https://artifacts.apis.io/freesolo/json-ld/freesolo-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/freesolo-context.jsonld
- group: design
  href: https://artifacts.apis.io/freesolo/vocabulary/freesolo-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/freesolo-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/freesolo/data-model/freesolo-data-model.yml
  title: ''
  type: DataModel
  url: data-model/freesolo-data-model.yml
- group: operate
  href: https://artifacts.apis.io/freesolo/changelog/freesolo-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/freesolo-changelog.yml
- group: design
  href: https://artifacts.apis.io/freesolo/errors/freesolo-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/freesolo-problem-types.yml
- group: design
  href: https://artifacts.apis.io/freesolo/conformance/freesolo-conformance.yml
  title: ''
  type: Conformance
  url: conformance/freesolo-conformance.yml
- group: agent
  href: https://artifacts.apis.io/freesolo/llms/freesolo-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/freesolo-llms.txt
- group: other
  href: https://artifacts.apis.io/freesolo/a2a/freesolo-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/freesolo-a2a.yml
- group: agent
  href: https://artifacts.apis.io/freesolo/well-known/freesolo-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/freesolo-well-known.yml
- group: other
  href: https://artifacts.apis.io/freesolo/hosts/freesolo-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/freesolo-hosts.yml
- group: other
  href: https://artifacts.apis.io/freesolo/vendors/freesolo-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/freesolo-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://freesolo.co/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://freesolo.co/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/freesolo-co
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.freesolo.co/changelog
- group: docs
  title: ''
  type: APIReference
  url: https://docs.freesolo.co/reference/cli
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.freesolo.co/quickstart
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.freesolo.co`
- group: auth
  href: https://artifacts.apis.io/freesolo/security/freesolo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/freesolo-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://freesolo.co
- group: docs
  title: ''
  type: Documentation
  url: https://docs.freesolo.co
- group: company
  title: ''
  type: Blog
  url: https://freesolo.co/blog
- group: operate
  title: ''
  type: Support
  url: https://freesolo.co/contact
created: '2026-12-16'
description: Freesolo is a full‑stack platform that provides tools for autonomous, efficient, and inexpensive training of small machine‑learning models. It offers a suite of services enabling developers to train, fine‑tune, and deploy models with minimal infrastructure overhead, targeting startups and research teams seeking rapid iteration and cost‑effective solutions.
image: https://freesolo.co/framer/assets/framerusercontent.com/images/tO68FzJwvzSgr1keWX0Z3bPRXt8.png
json_schemas:
- name: EvalRunUploadRequest
  property_count: 9
  slug: freesolo-eval-run-upload-request
- name: FlashEnvironmentPublishBody
  property_count: 11
  slug: freesolo-flash-environment-publish-body
- name: FlashTrainingCheckpointUpsertBody
  property_count: 10
  slug: freesolo-flash-training-checkpoint-upsert-body
- name: FlashTrainingRunUpsertBody
  property_count: 23
  slug: freesolo-flash-training-run-upsert-body
- name: TracesExportResponse
  property_count: 4
  slug: freesolo-traces-export-response
- name: TrainingRunRequest
  property_count: 15
  slug: freesolo-training-run-request
jsonld:
- class_count: 73
  name: Freesolo Context
  property_count: 161
  slug: freesolo-context
layout: provider
modified: '2026-12-16'
name: Freesolo
nav: Providers
network: true
overview: 'Freesolo publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 14 APIs, including Auth API, Billing API, Evals API, and 11 more. Tagged areas include Company, Machine Learning, Platform, Training, and Artificial Intelligence.


  The Freesolo catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Freesolo''s developer surface includes changelog, API reference, getting-started guide, documentation, engineering blog, support, and 19 more developer resources.'
random_paper: 23
rules:
- authorship: generated
  effective_rule_count: 81
  extends:
  - spectral:oas
  name: Freesolo API Rules
  rule_count: 40
  severity_counts:
    error: 32
    hint: 0
    info: 4
    warn: 4
  slug: freesolo-rules
score:
  band: developing
  composite: 41.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.44
      facet: regulatory
      mean: 15.1
      score: 12.2
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 40.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.22
  coverage:
    artifact_dirs: 19
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 21.2
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 61.9
    developer_ergonomics: 44.2
    discoverability: 73.2
    operational_transparency: 19.0
  previous_composite: 20.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 100.0
      total: 14
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: true
    score: 22.2
security:
- kind: domain-security
  name: Freesolo Domain Security
  slug: freesolo-domain-security
  summary_line: TLSv1.3 · HSTS
slug: freesolo
tags:
- Company
- Machine Learning
- Platform
- Training
- Artificial Intelligence
website: https://freesolo.co
---
