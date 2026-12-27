---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
  - security
  - sandbox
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
    consent_identity: signal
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 24.8
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API for Respondent platform providing survey and participant data operations.
  name: Respondent API
  slug: respondent-api
- baseURL: https://api-staging.respondent.io
  baseurl_source: declared
  description: Respondent API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-24); not the provider's own document.
  name: Respondent API
  slug: respondentinc-api
artifact_total: 11
asyncapis:
- description: ''
  name: Respondentinc Webhooks
  slug: respondentinc-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/respondentinc/plans/respondentinc-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/respondentinc-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/respondentinc/rules/respondentinc-rules.yml
  title: ''
  type: Spectral
  url: rules/respondentinc-rules.yml
- group: design
  href: https://artifacts.apis.io/respondentinc/json-ld/respondentinc-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/respondentinc-context.jsonld
- group: design
  href: https://artifacts.apis.io/respondentinc/vocabulary/respondentinc-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/respondentinc-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/respondentinc/asyncapi/respondentinc-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/respondentinc-webhooks.yml
- group: design
  href: https://artifacts.apis.io/respondentinc/data-model/respondentinc-data-model.yml
  title: ''
  type: DataModel
  url: data-model/respondentinc-data-model.yml
- group: operate
  href: https://artifacts.apis.io/respondentinc/changelog/respondentinc-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/respondentinc-changelog.yml
- group: start
  href: https://artifacts.apis.io/respondentinc/sandbox/respondentinc-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/respondentinc-sandbox.yml
- group: design
  href: https://artifacts.apis.io/respondentinc/conformance/respondentinc-conformance.yml
  title: ''
  type: Conformance
  url: conformance/respondentinc-conformance.yml
- group: agent
  href: https://artifacts.apis.io/respondentinc/llms/respondentinc-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/respondentinc-llms.txt
- group: other
  href: https://artifacts.apis.io/respondentinc/a2a/respondentinc-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/respondentinc-a2a.yml
- group: auth
  href: https://artifacts.apis.io/respondentinc/well-known/respondentinc-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/respondentinc-help-security.txt
- group: agent
  href: https://artifacts.apis.io/respondentinc/well-known/respondentinc-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/respondentinc-well-known.yml
- group: other
  href: https://artifacts.apis.io/respondentinc/hosts/respondentinc-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/respondentinc-hosts.yml
- group: other
  href: https://artifacts.apis.io/respondentinc/vendors/respondentinc-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/respondentinc-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.respondent.io/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.respondent.io/terms-conditions
- group: operate
  title: ''
  type: Support
  url: https://help.respondent.io/en/
- group: auth
  title: ''
  type: Security
  url: https://www.respondent.io/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.respondent.io/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.respondent.io/pricing
- group: operate
  title: ''
  type: ChangeLog
  url: https://developers.respondent.io/docs/Changelog/overview
- group: start
  title: ''
  type: SignUp
  url: https://app.respondent.io/signup/?signupAs=researcher
- group: start
  title: ''
  type: Login
  url: https://website.staging.respondent.io/next/researchers/login
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.respondent.io/docs/Getting-started/quickstart
- group: auth
  href: https://artifacts.apis.io/respondentinc/security/respondentinc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/respondentinc-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.respondent.io
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.respondent.io
- group: docs
  title: ''
  type: Documentation
  url: https://developers.respondent.io/docs
- group: docs
  title: ''
  type: APIReference
  url: https://developers.respondent.io/docs
- group: company
  title: ''
  type: Blog
  url: https://www.respondent.io/blog
coverage:
  checked: '2026-12-24'
  detail: Developers site provides only markdown docs (llms.txt) with no OpenAPI or other contract files.
  evidence:
  - status: '403'
    url: https://developers.respondent.io/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-20'
description: Respondent is a human network platform that connects researchers with millions of verified participants across the globe, enabling the recruitment for studies, data collection, and powering AI evaluation through a scalable, privacy‑focused infrastructure. The service offers tools for building surveys, managing panels, and integrating participant data into research workflows, supporting a wide range of academic, market‑research, and AI development use cases.
image: https://www.respondent.io/og/the-human-network.png
json_schemas:
- name: PatchV1ProjectsProjectidQuotaRequest
  property_count: 2
  slug: respondentinc-patch-v1-projects-projectid-quota-request
- name: PatchV1ProjectsProjectidQuotaResponse
  property_count: 9
  slug: respondentinc-patch-v1-projects-projectid-quota-response
- name: PostV1ProjectsProjectidQuotaRequest
  property_count: 1
  slug: respondentinc-post-v1-projects-projectid-quota-request
- name: PostV1ProjectsProjectidQuotaResponse
  property_count: 1
  slug: respondentinc-post-v1-projects-projectid-quota-response
jsonld:
- class_count: 4
  name: Respondentinc Context
  property_count: 11
  slug: respondentinc-context
layout: provider
modified: '2026-12-20'
name: Respondent
nav: Providers
network: true
overview: 'Respondent is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Research, Participants, Surveys, and Artificial Intelligence.


  The Respondent catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Respondent''s developer surface includes changelog, sandbox, support, pricing, signup flow, getting-started guide, documentation, and 24 more developer resources.'
plans:
- name: Respondent Plans Pricing
  plan_count: 15
  slug: respondentinc-plans-pricing
random_paper: 4
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: Respondent API Rules
  rule_count: 47
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 1
  slug: respondentinc-rules
score:
  band: developing
  composite: 49.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.31
      facet: regulatory
      mean: 15.1
      score: 23.8
      weight: 0.15
    base: 48.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.78
  coverage:
    artifact_dirs: 22
    catalog_earned: 71.8
    catalog_earned_first_party: 12.0
    catalog_gap: 43.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 68.1
    contract_governance: 35.6
    contract_quality: 31.7
    developer_ergonomics: 51.2
    discoverability: 83.9
    operational_transparency: 31.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: first-party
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
    score: 23.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Respondent Domain Security
  slug: respondentinc-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: respondentinc
tags:
- Company
- Research
- Participants
- Surveys
- Artificial Intelligence
website: https://www.respondent.io
---
