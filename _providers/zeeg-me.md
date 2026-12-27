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
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 40.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Zeeg public API documentation.
  name: Zeeg Public API
  slug: zeeg-public-api
- baseURL: https://api.zeeg.me/v2
  baseurl_source: declared
  description: Zeeg public API documentation.
  name: Zeeg Public API API
  slug: zeeg-public-api-api
artifact_total: 14
asyncapis:
- description: ''
  name: Zeeg Me Webhooks
  slug: zeeg-me-webhooks
common:
- group: commercial
  title: ''
  type: TermsOfService
  url: https://zeeg.me/en/legal/terms
- group: docs
  title: ''
  type: Documentation
  url: https://developer.zeeg.me/
- group: docs
  title: ''
  type: APIReference
  url: https://developer.zeeg.me/llms.txt
- group: commercial
  href: https://artifacts.apis.io/zeeg-me/plans/zeeg-me-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/zeeg-me-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/zeeg-me/rules/zeeg-me-rules.yml
  title: ''
  type: Spectral
  url: rules/zeeg-me-rules.yml
- group: design
  href: https://artifacts.apis.io/zeeg-me/json-ld/zeeg-me-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/zeeg-me-context.jsonld
- group: design
  href: https://artifacts.apis.io/zeeg-me/vocabulary/zeeg-me-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/zeeg-me-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/zeeg-me/asyncapi/zeeg-me-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/zeeg-me-webhooks.yml
- group: design
  href: https://artifacts.apis.io/zeeg-me/data-model/zeeg-me-data-model.yml
  title: ''
  type: DataModel
  url: data-model/zeeg-me-data-model.yml
- group: build
  href: https://artifacts.apis.io/zeeg-me/cli/zeeg-me-cli.yml
  title: ''
  type: CLI
  url: cli/zeeg-me-cli.yml
- group: design
  href: https://artifacts.apis.io/zeeg-me/conventions/zeeg-me-conventions.yml
  title: ''
  type: Conventions
  url: conventions/zeeg-me-conventions.yml
- group: auth
  href: https://artifacts.apis.io/zeeg-me/authentication/zeeg-me-authentication.yml
  title: ''
  type: Authentication
  url: authentication/zeeg-me-authentication.yml
- group: design
  href: https://artifacts.apis.io/zeeg-me/errors/zeeg-me-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/zeeg-me-problem-types.yml
- group: design
  href: https://artifacts.apis.io/zeeg-me/conformance/zeeg-me-conformance.yml
  title: ''
  type: Conformance
  url: conformance/zeeg-me-conformance.yml
- group: agent
  href: https://artifacts.apis.io/zeeg-me/llms/zeeg-me-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/zeeg-me-llms.txt
- group: other
  href: https://artifacts.apis.io/zeeg-me/a2a/zeeg-me-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/zeeg-me-a2a.yml
- group: agent
  href: https://artifacts.apis.io/zeeg-me/well-known/zeeg-me-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/zeeg-me-well-known.yml
- group: other
  href: https://artifacts.apis.io/zeeg-me/hosts/zeeg-me-hosts.yml
  title: ''
  type: Hosts
  url: hosts/zeeg-me-hosts.yml
- group: other
  href: https://artifacts.apis.io/zeeg-me/vendors/zeeg-me-vendors.yml
  title: ''
  type: Vendors
  url: vendors/zeeg-me-vendors.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.zeeg.me/introduction
- group: operate
  title: ''
  type: ChangeLog
  url: https://zeeg.me/en/changelog
- group: company
  title: ''
  type: Blog
  url: https://zeeg.me/en/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.zeeg.me/quickstart
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Zeeg
- group: auth
  href: https://artifacts.apis.io/zeeg-me/security/zeeg-me-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zeeg-me-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://zeeg.me/
- group: commercial
  title: ''
  type: Pricing
  url: https://zeeg.me/en/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://zeeg.me/en/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://zeeg.me/en/contact
created: '2026-11-29'
description: Zeeg provides an AI-powered phone agent and scheduling platform that answers calls, books appointments, manages contacts, and automates workflows. It offers features like AI receptionist, outbound calls, online booking, event pages, routing forms, round‑robin meeting scheduling, and integrations with Apple Calendar, HubSpot, Salesforce, and Pipedrive. Targeted at law firms, tax advisors, insurance brokers, consultants, medical practices, and other service businesses, Zeeg aims to reduce scheduling time and improve customer engagement.
image: https://zeeg.me/site-scripts/webflow/6482fc3b808f4e9db58cd9db/6a01f810797738dc77a23fbf_zeeg-book-smarter-grow-faster.png
json_schemas:
- name: AiAgentCallDetail
  property_count: 26
  slug: zeeg-me-ai-agent-call-detail
- name: ScheduledEvent
  property_count: 19
  slug: zeeg-me-scheduled-event
- name: ScheduledInvitee
  property_count: 21
  slug: zeeg-me-scheduled-invitee
- name: SchedulingPageCreate
  property_count: 15
  slug: zeeg-me-scheduling-page-create
- name: SchedulingPageDetail
  property_count: 28
  slug: zeeg-me-scheduling-page-detail
- name: SchedulingPage
  property_count: 21
  slug: zeeg-me-scheduling-page
jsonld:
- class_count: 69
  name: Zeeg Me Context
  property_count: 281
  slug: zeeg-me-context
layout: provider
modified: '2026-11-29'
name: Zeeg
nav: Providers
network: true
overview: 'Zeeg publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including Public API API, and 1 more. Tagged areas include Artificial Intelligence, Phone, Scheduling, Automation, and CRM.


  The Zeeg catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Zeeg''s developer surface includes documentation, API reference, CLI, authentication, changelog, engineering blog, getting-started guide, and 22 more developer resources.'
plans:
- name: Zeeg Plans Pricing
  plan_count: 6
  slug: zeeg-me-plans-pricing
random_paper: 2
rules:
- authorship: generated
  effective_rule_count: 113
  extends:
  - spectral:oas
  name: Zeeg API Rules
  rule_count: 72
  severity_counts:
    error: 59
    hint: 0
    info: 2
    warn: 11
  slug: zeeg-me-rules
score:
  band: developing
  composite: 54.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.98
      facet: regulatory
      mean: 15.1
      score: 21.6
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 51.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.31
  coverage:
    artifact_dirs: 24
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 56.6
    developer_ergonomics: 65.1
    discoverability: 83.9
    operational_transparency: 26.2
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 54.3
  provenance:
    conformance: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
security:
- kind: authentication
  name: Zeeg Authentication
  slug: zeeg-me-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Zeeg Domain Security
  slug: zeeg-me-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: zeeg-me
tags:
- Artificial Intelligence
- Phone
- Scheduling
- Automation
- CRM
website: https://zeeg.me/
---
