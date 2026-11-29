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
    agent_skills: derived
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 15.3
  scored_at: '2026-11-28'
api_count: 1
apis:
- description: Post and fund tasks, track automatic payments and reject submissions from your own server.
  name: Microworker API
  slug: microworker-api
- baseURL: https://microworker.app/api/v1
  baseurl_source: declared
  description: Post and fund tasks, track automatic payments and reject submissions from your own server.
  name: Microworker API V1 API
  slug: microworker-api-v1-api
artifact_total: 16
asyncapis:
- description: ''
  name: Microworker Webhooks
  slug: microworker-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/microworker/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/microworker/llms/microworker-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/microworker-llms.txt
- group: design
  href: https://artifacts.apis.io/microworker/rules/microworker-rules.yml
  title: ''
  type: Spectral
  url: rules/microworker-rules.yml
- group: design
  href: https://artifacts.apis.io/microworker/json-ld/microworker-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/microworker-context.jsonld
- group: design
  href: https://artifacts.apis.io/microworker/vocabulary/microworker-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/microworker-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/microworker/asyncapi/microworker-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/microworker-webhooks.yml
- group: design
  href: https://artifacts.apis.io/microworker/data-model/microworker-data-model.yml
  title: ''
  type: DataModel
  url: data-model/microworker-data-model.yml
- group: design
  href: https://artifacts.apis.io/microworker/errors/microworker-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/microworker-problem-types.yml
- group: design
  href: https://artifacts.apis.io/microworker/conformance/microworker-conformance.yml
  title: ''
  type: Conformance
  url: conformance/microworker-conformance.yml
- group: other
  href: https://artifacts.apis.io/microworker/hosts/microworker-hosts.yml
  title: ''
  type: Hosts
  url: hosts/microworker-hosts.yml
- group: other
  href: https://artifacts.apis.io/microworker/vendors/microworker-vendors.yml
  title: ''
  type: Vendors
  url: vendors/microworker-vendors.yml
- group: docs
  title: ''
  type: APIReference
  url: https://microworker.app/developers/
- group: auth
  href: https://artifacts.apis.io/microworker/security/microworker-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/microworker-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://microworker.app
- group: docs
  title: ''
  type: Documentation
  url: https://microworker.app/developers
- group: operate
  title: ''
  type: Support
  url: https://microworker.app/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://microworker.app/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://microworker.app/privacy
- group: start
  title: ''
  type: SignUp
  url: https://microworker.app/register
- group: commercial
  href: https://artifacts.apis.io/microworker/terms/microworker-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/microworker-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/microworker/privacy/microworker-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/microworker-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/microworker/eligibility/microworker-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/microworker-eligibility.yml
coverage:
  detail: No API contract found; provider offers a marketplace service without a public API.
  evidence:
  - status: 200
    url: https://microworker.app/developers/
  reason: not-a-software-company
  state: none
created: '2026-10-22'
description: Microworker is a marketplace that connects employers with a global workforce to complete small online tasks such as data entry, testing, surveys, research, feedback, and social‑media engagement. Employers post detailed instructions and set rewards, while workers submit proof of completion for review. The platform supports upfront funding of tasks, automated review, and payment to workers via the Microworker account, with withdrawals available in USDT or USDC from a $5 minimum and no platform fee on earnings.
image: https://microworker.app/assets/og-image-v3.png
json_schemas:
- name: LiveEditBody
  property_count: 6
  slug: microworker-live-edit-body
- name: ResizeResult
  property_count: 11
  slug: microworker-resize-result
- name: Submission
  property_count: 29
  slug: microworker-submission
- name: TaskCreate
  property_count: 19
  slug: microworker-task-create
- name: Task
  property_count: 35
  slug: microworker-task
- name: TaskUpdate
  property_count: 14
  slug: microworker-task-update
jsonld:
- class_count: 30
  name: Microworker Context
  property_count: 156
  slug: microworker-context
layout: provider
modified: '2026-10-22'
name: Microworker
nav: Providers
network: true
overview: 'Microworker publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including API V1 API, and 1 more. Tagged areas include Marketplace, Data Entry, Testing, Surveys, and Social Media Engagement.


  The Microworker catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Microworker''s developer surface includes API reference, documentation, support, signup flow, and 18 more developer resources.'
random_paper: 8
rules:
- authorship: generated
  effective_rule_count: 112
  extends:
  - spectral:oas
  name: Microworker API Rules
  rule_count: 71
  severity_counts:
    error: 64
    hint: 0
    info: 3
    warn: 4
  slug: microworker-rules
score:
  band: developing
  composite: 40.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.36
      facet: regulatory
      mean: 15.1
      score: 12.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 41.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.97
  coverage:
    artifact_dirs: 24
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.4
  facets:
    access_clarity: 38.3
    contract_governance: 35.6
    contract_quality: 64.9
    developer_ergonomics: 23.2
    discoverability: 73.2
    operational_transparency: 7.1
  previous_composite: 39.6
  provenance:
    conformance: first-party
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.7
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/microworker/microworker-2026-11-03T135554.png
security:
- kind: domain-security
  name: Microworker Domain Security
  slug: microworker-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 4
skills:
- name: microworker-create-and-publish-task
  slug: microworker-create-and-publish-task
- name: microworker-manage-live-task
  slug: microworker-manage-live-task
- name: microworker-review-submissions
  slug: microworker-review-submissions
- name: microworker-webhook-setup-and-verify
  slug: microworker-webhook-setup-and-verify
slug: microworker
tags:
- Marketplace
- Data Entry
- Testing
- Surveys
- Social Media Engagement
website: https://microworker.app
---
