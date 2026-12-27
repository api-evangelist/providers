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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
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
    pagination_ratio: false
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
  score: 36.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 17
  human_in_the_loop: 1
  name: Feyn Agentic Access
  operation_count: 38
  slug: feyn-agentic-access
  summary_line: 38 operations · 17 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.feyn.ai
  baseurl_source: declared
  description: The Cutout API from Feyn, for cutout.
  name: Feyn Cutout API
  slug: feyn-cutout-api
- baseURL: https://api.feyn.ai
  baseurl_source: declared
  description: The Extract API from Feyn, for extract.
  name: Feyn Extract API
  slug: feyn-extract-api
- baseURL: https://api.feyn.ai
  baseurl_source: declared
  description: The Health API from Feyn, for health.
  name: Feyn Health API
  slug: feyn-health-api
- baseURL: https://api.feyn.ai
  baseurl_source: declared
  description: The Judgments API from Feyn, for judgments.
  name: Feyn Judgments API
  slug: feyn-judgments-api
- baseURL: https://api.feyn.ai
  baseurl_source: declared
  description: The Models API from Feyn, for models.
  name: Feyn Models API
  slug: feyn-models-api
- baseURL: https://api.feyn.ai
  baseurl_source: declared
  description: The Observability API from Feyn, for observability.
  name: Feyn Observability API
  slug: feyn-observability-api
- baseURL: https://api.feyn.ai
  baseurl_source: declared
  description: The Projects API from Feyn, for projects.
  name: Feyn Projects API
  slug: feyn-projects-api
- baseURL: https://api.feyn.ai
  baseurl_source: declared
  description: The Scores API from Feyn, for scores.
  name: Feyn Scores API
  slug: feyn-scores-api
- baseURL: https://api.feyn.ai
  baseurl_source: declared
  description: The Systemone API from Feyn, for systemone.
  name: Feyn Systemone API
  slug: feyn-systemone-api
- baseURL: https://api.feyn.ai
  baseurl_source: declared
  description: The Traces API from Feyn, for traces.
  name: Feyn Traces API
  slug: feyn-traces-api
- baseURL: https://api.feyn.ai
  baseurl_source: declared
  description: The Tune API from Feyn, for tune.
  name: Feyn Tune API
  slug: feyn-tune-api
- baseURL: https://api.feyn.ai
  baseurl_source: declared
  description: The Chat Completions API from Feyn, for chat completions.
  name: Feyn Chat Completions API
  slug: feyn-chat-completions-api
artifact_total: 22
common:
- group: agent
  href: https://artifacts.apis.io/feyn/agentic-access/feyn-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/feyn-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/feyn/plans/feyn-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/feyn-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/feyn/rules/feyn-rules.yml
  title: ''
  type: Spectral
  url: rules/feyn-rules.yml
- group: design
  href: https://artifacts.apis.io/feyn/json-ld/feyn-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/feyn-context.jsonld
- group: design
  href: https://artifacts.apis.io/feyn/vocabulary/feyn-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/feyn-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/feyn/data-model/feyn-data-model.yml
  title: ''
  type: DataModel
  url: data-model/feyn-data-model.yml
- group: design
  href: https://artifacts.apis.io/feyn/conventions/feyn-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/feyn-conventions.yml
- group: design
  href: https://artifacts.apis.io/feyn/conventions/feyn-conventions.yml
  title: ''
  type: Conventions
  url: conventions/feyn-conventions.yml
- group: auth
  href: https://artifacts.apis.io/feyn/authentication/feyn-authentication.yml
  title: ''
  type: Authentication
  url: authentication/feyn-authentication.yml
- group: design
  href: https://artifacts.apis.io/feyn/errors/feyn-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/feyn-problem-types.yml
- group: design
  href: https://artifacts.apis.io/feyn/conformance/feyn-conformance.yml
  title: ''
  type: Conformance
  url: conformance/feyn-conformance.yml
- group: agent
  href: https://artifacts.apis.io/feyn/llms/feyn-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/feyn-llms.txt
- group: other
  href: https://artifacts.apis.io/feyn/a2a/feyn-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/feyn-a2a.yml
- group: agent
  href: https://artifacts.apis.io/feyn/well-known/feyn-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/feyn-well-known.yml
- group: other
  href: https://artifacts.apis.io/feyn/hosts/feyn-hosts.yml
  title: ''
  type: Hosts
  url: hosts/feyn-hosts.yml
- group: other
  href: https://artifacts.apis.io/feyn/vendors/feyn-vendors.yml
  title: ''
  type: Vendors
  url: vendors/feyn-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://feyn.ai/terms-of-service
- group: operate
  title: ''
  type: StatusPage
  url: https://status.feyn.ai
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://feyn.ai/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/feyninc
- group: company
  title: ''
  type: Blog
  url: https://feyn.ai/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.feyn.ai/quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://docs.feyn.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.feyn.ai
- group: docs
  title: ''
  type: APIReference
  url: https://docs.feyn.ai/llms.txt
- group: auth
  href: https://artifacts.apis.io/feyn/security/feyn-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/feyn-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.usefeyn.com
created: '2026-12-16'
description: Feyn is an AI-first platform that provides inference APIs compatible with OpenAI, enabling developers to integrate advanced language and vision models into their applications. The company offers a suite of tools for model training, data labeling, and deployment, along with open-source libraries and datasets. Feyn focuses on accelerating AI adoption by simplifying model access, providing robust monitoring, and supporting custom fine‑tuning. Their services include a public inference endpoint at api.feyn.ai, a developer portal, extensive documentation, and community resources.
image: https://feyn.ai/og-v2.png
json_schemas:
- name: Trace
  property_count: 11
  slug: feyn-trace
- name: TuneCheckpoint
  property_count: 13
  slug: feyn-tune-checkpoint
- name: TuneModel
  property_count: 7
  slug: feyn-tune-model
- name: TuneRun
  property_count: 20
  slug: feyn-tune-run
jsonld:
- class_count: 6
  name: Feyn Context
  property_count: 47
  slug: feyn-context
layout: provider
modified: '2026-12-16'
name: Feyn
nav: Providers
network: true
overview: 'Feyn publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Cutout API, Extract API, Health API, and 9 more. Tagged areas include Company, Artificial Intelligence, Machine Learning, Inference, and Developer Platform.


  The Feyn catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Feyn''s developer surface includes authentication, engineering blog, getting-started guide, documentation, API reference, and 22 more developer resources.'
plans:
- name: Feyn Plans Pricing
  plan_count: 5
  slug: feyn-plans-pricing
random_paper: 34
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: Feyn API Rules
  rule_count: 43
  severity_counts:
    error: 34
    hint: 0
    info: 2
    warn: 7
  slug: feyn-rules
score:
  band: developing
  composite: 50.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.39
      facet: regulatory
      mean: 15.1
      score: 17.7
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 49.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.98
  coverage:
    artifact_dirs: 22
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 72.0
    developer_ergonomics: 51.2
    discoverability: 73.2
    operational_transparency: 19.0
  previous_composite: 50.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 12
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
security:
- kind: authentication
  name: Feyn Authentication
  slug: feyn-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Feyn Domain Security
  slug: feyn-domain-security
  summary_line: TLSv1.3 · DMARC
slug: feyn
tags:
- Company
- Artificial Intelligence
- Machine Learning
- Inference
- Developer Platform
website: https://www.usefeyn.com
---
