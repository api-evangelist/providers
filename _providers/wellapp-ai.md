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
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 37.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.wellapp.ai
  baseurl_source: declared
  description: Well App Inc. API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-28); not the provider's own document.
  name: Well App Inc. API
  slug: wellapp-ai-api
artifact_total: 12
asyncapis:
- description: ''
  name: Wellapp Ai Webhooks
  slug: wellapp-ai-webhooks
common:
- group: design
  href: https://artifacts.apis.io/wellapp-ai/rules/wellapp-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/wellapp-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/wellapp-ai/json-ld/wellapp-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/wellapp-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/wellapp-ai/vocabulary/wellapp-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/wellapp-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/wellapp-ai/asyncapi/wellapp-ai-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/wellapp-ai-webhooks.yml
- group: design
  href: https://artifacts.apis.io/wellapp-ai/data-model/wellapp-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/wellapp-ai-data-model.yml
- group: build
  href: https://artifacts.apis.io/wellapp-ai/cli/wellapp-ai-cli.yml
  title: ''
  type: CLI
  url: cli/wellapp-ai-cli.yml
- group: operate
  href: https://artifacts.apis.io/wellapp-ai/changelog/wellapp-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/wellapp-ai-changelog.yml
- group: auth
  href: https://artifacts.apis.io/wellapp-ai/authentication/wellapp-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/wellapp-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/wellapp-ai/conformance/wellapp-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/wellapp-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/wellapp-ai/llms/wellapp-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/wellapp-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/wellapp-ai/a2a/wellapp-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/wellapp-ai-a2a.yml
- group: agent
  href: https://artifacts.apis.io/wellapp-ai/well-known/wellapp-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/wellapp-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/wellapp-ai/hosts/wellapp-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/wellapp-ai-hosts.yml
- group: start
  title: ''
  type: Sandbox
  url: https://wellapp.ai/integrations/playground/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/WellApp-ai
- group: operate
  title: ''
  type: ChangeLog
  url: https://wellapp.ai/docs/mcp/changelog/
- group: auth
  href: https://artifacts.apis.io/wellapp-ai/security/wellapp-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wellapp-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://wellapp.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://wellapp.ai/docs/mcp/cli/
- group: docs
  title: ''
  type: Documentation
  url: https://wellapp.ai/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://wellapp.ai/docs/mcp/introduction/
- group: start
  title: ''
  type: GettingStarted
  url: https://wellapp.ai/docs/mcp/quickstart/
- group: operate
  title: ''
  type: Support
  url: https://wellapp.ai/support/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://wellapp.ai/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://wellapp.ai/terms/
coverage:
  checked: '2026-11-28'
  detail: Documentation is available as Markdown but no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found.
  evidence:
  - status: 200
    url: https://docs.wellapp.ai/api-reference/get-started.md
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-28'
description: Well App Inc. provides an AI‑powered personal assistant platform that helps users capture, organize, and act on information across devices and messaging apps. By integrating with WhatsApp, iMessage, Apple Watch, and web browsers, the Well card lets users record tasks, reminders, and notes via simple conversations. The service automates admin work such as invoice handling, receipt management, and client communications, aiming to reduce reliance on human assistants and streamline daily workflows for individuals and small teams.
image: https://wellapp.ai/og/home-v3.jpg
json_schemas:
- name: DeleteV1MediasIdResponse
  property_count: 3
  slug: wellapp-ai-delete-v1-medias-id-response
- name: GetV1AccountsIdResponse
  property_count: 4
  slug: wellapp-ai-get-v1-accounts-id-response
- name: GetV1CardsIdResponse
  property_count: 4
  slug: wellapp-ai-get-v1-cards-id-response
- name: GetV1PhonesIdResponse
  property_count: 4
  slug: wellapp-ai-get-v1-phones-id-response
- name: GetV1SubscriptionsWebhooksIdResponse
  property_count: 3
  slug: wellapp-ai-get-v1-subscriptions-webhooks-id-response
- name: PostV1MediasRequest
  property_count: 11
  slug: wellapp-ai-post-v1-medias-request
jsonld:
- class_count: 13
  name: Wellapp Ai Context
  property_count: 7
  slug: wellapp-ai-context
layout: provider
modified: '2026-11-28'
name: Well App Inc.
nav: Providers
network: true
overview: 'Well App Inc. is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Personal Assistant, Productivity, Automation, and Messaging Integration.


  The Well App Inc. catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Well App Inc.''s developer surface includes CLI, changelog, authentication, sandbox, documentation, API reference, getting-started guide, and 18 more developer resources.'
random_paper: 4
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Well App Inc. API Rules
  rule_count: 46
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 1
  slug: wellapp-ai-rules
score:
  band: thin
  composite: 39.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    base: 38.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.27
  coverage:
    artifact_dirs: 21
    catalog_earned: 59.8
    catalog_earned_first_party: 0.0
    catalog_gap: 55.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 32.2
    developer_ergonomics: 69.8
    discoverability: 73.2
    operational_transparency: 26.2
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 39.3
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Well App Inc. Authentication
  slug: wellapp-ai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Well App Inc. Domain Security
  slug: wellapp-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: wellapp-ai
tags:
- Artificial Intelligence
- Personal Assistant
- Productivity
- Automation
- Messaging Integration
website: https://wellapp.ai/
---
