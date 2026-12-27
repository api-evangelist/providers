---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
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
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 35.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 1
  name: Phở Chat Agentic Access
  operation_count: 8
  slug: pho-chat-agentic-access
  summary_line: 8 operations · 3 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.pho.chat/v1
  baseurl_source: declared
  description: The Agents API from Phở Chat — 1 operation(s) for agents.
  name: Phở Chat Agents API
  slug: pho-chat-agents-api
- baseURL: https://api.pho.chat/v1
  baseurl_source: declared
  description: The Artifacts API from Phở Chat — 1 operation(s) for artifacts.
  name: Phở Chat Artifacts API
  slug: pho-chat-artifacts-api
- baseURL: https://api.pho.chat/v1
  baseurl_source: declared
  description: The Runs API from Phở Chat — 5 operation(s) for runs.
  name: Phở Chat Runs API
  slug: pho-chat-runs-api
artifact_total: 17
asyncapis:
- description: ''
  name: Pho Chat Webhooks
  slug: pho-chat-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/pho-chat/agentic-access/pho-chat-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/pho-chat-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/pho-chat/plans/pho-chat-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pho-chat-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/pho-chat/rules/pho-chat-rules.yml
  title: ''
  type: Spectral
  url: rules/pho-chat-rules.yml
- group: design
  href: https://artifacts.apis.io/pho-chat/json-ld/pho-chat-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/pho-chat-context.jsonld
- group: design
  href: https://artifacts.apis.io/pho-chat/vocabulary/pho-chat-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/pho-chat-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/pho-chat/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/pho-chat/asyncapi/pho-chat-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/pho-chat-webhooks.yml
- group: design
  href: https://artifacts.apis.io/pho-chat/data-model/pho-chat-data-model.yml
  title: ''
  type: DataModel
  url: data-model/pho-chat-data-model.yml
- group: operate
  href: https://artifacts.apis.io/pho-chat/changelog/pho-chat-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/pho-chat-changelog.yml
- group: design
  href: https://artifacts.apis.io/pho-chat/conventions/pho-chat-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/pho-chat-conventions.yml
- group: design
  href: https://artifacts.apis.io/pho-chat/conventions/pho-chat-conventions.yml
  title: ''
  type: Conventions
  url: conventions/pho-chat-conventions.yml
- group: design
  href: https://artifacts.apis.io/pho-chat/errors/pho-chat-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/pho-chat-problem-types.yml
- group: design
  href: https://artifacts.apis.io/pho-chat/conformance/pho-chat-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pho-chat-conformance.yml
- group: agent
  href: https://artifacts.apis.io/pho-chat/llms/pho-chat-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pho-chat-llms.txt
- group: other
  href: https://artifacts.apis.io/pho-chat/a2a/pho-chat-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/pho-chat-a2a.yml
- group: other
  href: https://artifacts.apis.io/pho-chat/hosts/pho-chat-hosts.yml
  title: ''
  type: Hosts
  url: hosts/pho-chat-hosts.yml
- group: other
  href: https://artifacts.apis.io/pho-chat/vendors/pho-chat-vendors.yml
  title: ''
  type: Vendors
  url: vendors/pho-chat-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pho.chat/legal/terms
- group: operate
  title: ''
  type: Roadmap
  url: https://pho.chat/roadmap
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pho.chat/legal/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://pho.chat/pricing
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.pho.chat/changelog/march-2026
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.pho.chat/quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://docs.pho.chat/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.pho.chat/llms.txt
- group: auth
  href: https://artifacts.apis.io/pho-chat/authentication/pho-chat-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pho-chat-authentication.yml
- group: auth
  href: https://artifacts.apis.io/pho-chat/security/pho-chat-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pho-chat-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://pho.chat/
created: '2026-11-20'
description: Phở Chat provides AI-powered citation and research assistance for clinicians, researchers, and pharmacists. It offers real-time, citation‑backed answers, systematic review tools, drug interaction checks, and multi‑agent deep research, all grounded in verified PubMed, DOI, and OpenAlex sources. The platform runs on Google Cloud infrastructure, supports BYOK, and includes free and paid plans for individuals and enterprises.
image: https://pho.chat/og-en.png
json_schemas:
- name: AgentList
  property_count: 2
  slug: pho-chat-agent-list
- name: ArtifactWithContent
  property_count: 9
  slug: pho-chat-artifact-with-content
- name: CreateRun
  property_count: 6
  slug: pho-chat-create-run
- name: EventPage
  property_count: 4
  slug: pho-chat-event-page
- name: RunDetail
  property_count: 18
  slug: pho-chat-run-detail
- name: Run
  property_count: 16
  slug: pho-chat-run
jsonld:
- class_count: 8
  name: Pho Chat Context
  property_count: 27
  slug: pho-chat-context
layout: provider
modified: '2026-11-20'
name: Phở Chat
nav: Providers
network: true
overview: 'Phở Chat publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Agents API, Artifacts API, and Runs API. Tagged areas include Artificial Intelligence, Healthcare, Research, Citations, and Clinical.


  The Phở Chat catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Phở Chat''s developer surface includes changelog, pricing, getting-started guide, documentation, API reference, authentication, and 22 more developer resources.'
plans:
- name: Phở Chat Plans Pricing
  plan_count: 4
  slug: pho-chat-plans-pricing
random_paper: 28
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: Phở Chat API Rules
  rule_count: 42
  severity_counts:
    error: 37
    hint: 0
    info: 3
    warn: 2
  slug: pho-chat-rules
score:
  band: developing
  composite: 49.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.2
      facet: regulatory
      mean: 12.1
      score: 13.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.56
  coverage:
    artifact_dirs: 25
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 69.3
    developer_ergonomics: 45.8
    discoverability: 73.2
    operational_transparency: 26.2
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 49.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 13.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Phở Chat Authentication
  slug: pho-chat-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Phở Chat Domain Security
  slug: pho-chat-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: pho-chat-agent
  slug: pho-chat-agent
  url: https://artifacts.apis.io/pho-chat/skills/pho-chat-agent.md
slug: pho-chat
tags:
- Artificial Intelligence
- Healthcare
- Research
- Citations
- Clinical
website: https://pho.chat/
---
