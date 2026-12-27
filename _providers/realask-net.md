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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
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
    event_surface_described: verified
    idempotency: verified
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
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 33.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Realask Agentic Access
  operation_count: 6
  slug: realask-net-agentic-access
  summary_line: 6 operations · 3 acting
api_count: 1
apis:
- baseURL: https://realask.net
  baseurl_source: declared
  description: The Jobs API from Realask — 4 operation(s) for jobs.
  name: Realask Jobs API
  slug: realask-net-jobs-api
- baseURL: https://realask.net
  baseurl_source: declared
  description: The Quotes API from Realask — 2 operation(s) for quotes.
  name: Realask Quotes API
  slug: realask-net-quotes-api
artifact_total: 15
asyncapis:
- description: ''
  name: Realask Net Webhooks
  slug: realask-net-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/realask-net/agentic-access/realask-net-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/realask-net-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/realask-net/rules/realask-net-rules.yml
  title: ''
  type: Spectral
  url: rules/realask-net-rules.yml
- group: design
  href: https://artifacts.apis.io/realask-net/json-ld/realask-net-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/realask-net-context.jsonld
- group: design
  href: https://artifacts.apis.io/realask-net/vocabulary/realask-net-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/realask-net-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/realask-net/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/realask-net/asyncapi/realask-net-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/realask-net-webhooks.yml
- group: design
  href: https://artifacts.apis.io/realask-net/data-model/realask-net-data-model.yml
  title: ''
  type: DataModel
  url: data-model/realask-net-data-model.yml
- group: design
  href: https://artifacts.apis.io/realask-net/conventions/realask-net-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/realask-net-conventions.yml
- group: design
  href: https://artifacts.apis.io/realask-net/conventions/realask-net-conventions.yml
  title: ''
  type: Conventions
  url: conventions/realask-net-conventions.yml
- group: design
  href: https://artifacts.apis.io/realask-net/errors/realask-net-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/realask-net-problem-types.yml
- group: design
  href: https://artifacts.apis.io/realask-net/conformance/realask-net-conformance.yml
  title: ''
  type: Conformance
  url: conformance/realask-net-conformance.yml
- group: agent
  href: https://artifacts.apis.io/realask-net/llms/realask-net-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/realask-net-llms.txt
- group: agent
  href: https://artifacts.apis.io/realask-net/well-known/realask-net-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/realask-net-well-known.yml
- group: other
  href: https://artifacts.apis.io/realask-net/hosts/realask-net-hosts.yml
  title: ''
  type: Hosts
  url: hosts/realask-net-hosts.yml
- group: other
  href: https://artifacts.apis.io/realask-net/vendors/realask-net-vendors.yml
  title: ''
  type: Vendors
  url: vendors/realask-net-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://realask.net/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://realask.net/privacy
- group: docs
  title: ''
  type: APIReference
  url: https://realask.net/llms.txt
- group: auth
  href: https://artifacts.apis.io/realask-net/authentication/realask-net-authentication.yml
  title: ''
  type: Authentication
  url: authentication/realask-net-authentication.yml
- group: auth
  href: https://artifacts.apis.io/realask-net/security/realask-net-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/realask-net-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://realask.net/
created: '2026-11-22'
description: Realask provides verified answers from the real world for AI agents. It operates in the United States, offering a verification service that ensures AI agents receive accurate, trustworthy information. The platform emphasizes privacy, with contact via hello@realask.net, and includes clear terms, privacy policy, and opt‑out options. Realask does not handle sales calls, marketing, or financial transactions directly, focusing solely on delivering reliable data to AI systems.
json_schemas:
- name: CreateJobRequest
  property_count: 1
  slug: realask-net-create-job-request
- name: JobCreatedResponse
  property_count: 9
  slug: realask-net-job-created-response
- name: JobResultResponse
  property_count: 11
  slug: realask-net-job-result-response
- name: JobStatusResponse
  property_count: 7
  slug: realask-net-job-status-response
- name: QuoteRequest
  property_count: 9
  slug: realask-net-quote-request
- name: QuoteResponse
  property_count: 10
  slug: realask-net-quote-response
jsonld:
- class_count: 8
  name: Realask Net Context
  property_count: 37
  slug: realask-net-context
layout: provider
modified: '2026-11-22'
name: Realask
nav: Providers
network: true
overview: 'Realask publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Jobs API and Quotes API. Tagged areas include Company, Artificial Intelligence, Verification, Data, and Privacy.


  The Realask catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Realask''s developer surface includes API reference, authentication, and 19 more developer resources.'
random_paper: 31
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Realask API Rules
  rule_count: 46
  severity_counts:
    error: 42
    hint: 0
    info: 3
    warn: 1
  slug: realask-net-rules
score:
  band: thin
  composite: 34.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 35.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.77
  coverage:
    artifact_dirs: 21
    catalog_earned: 60.8
    catalog_earned_first_party: 0.0
    catalog_gap: 54.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 68.6
    developer_ergonomics: 20.3
    discoverability: 69.6
    operational_transparency: 7.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 34.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Realask Authentication
  slug: realask-net-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Realask Domain Security
  slug: realask-net-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 1
skills:
- name: realask-net-quote-and-run-job
  slug: realask-net-quote-and-run-job
  url: https://artifacts.apis.io/realask-net/skills/realask-net-quote-and-run-job.md
slug: realask-net
tags:
- Company
- Artificial Intelligence
- Verification
- Data
- Privacy
website: https://realask.net/
---
