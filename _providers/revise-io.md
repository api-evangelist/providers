---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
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
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: verified
    idempotency: documented
    markdown_negotiation: na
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 37.7
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Revise provides an API for document editing, AI‑assisted features and integration with large language models.
  name: Revise API
  slug: revise-api
- description: 'Revise API as documented publicly: 42 operations. Contract generated from the documentation by API Evangelist (2026-11-23); not the provider''s own document.'
  name: Revise API
  slug: revise-io-api
artifact_total: 14
asyncapis:
- description: ''
  name: Revise Io Webhooks
  slug: revise-io-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/revise-io/plans/revise-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/revise-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/revise-io/rules/revise-io-rules.yml
  title: ''
  type: Spectral
  url: rules/revise-io-rules.yml
- group: design
  href: https://artifacts.apis.io/revise-io/json-ld/revise-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/revise-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/revise-io/vocabulary/revise-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/revise-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/revise-io/asyncapi/revise-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/revise-io-webhooks.yml
- group: design
  href: https://artifacts.apis.io/revise-io/data-model/revise-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/revise-io-data-model.yml
- group: operate
  href: https://artifacts.apis.io/revise-io/changelog/revise-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/revise-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/revise-io/conventions/revise-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/revise-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/revise-io/conventions/revise-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/revise-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/revise-io/authentication/revise-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/revise-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/revise-io/conformance/revise-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/revise-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/revise-io/llms/revise-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/revise-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/revise-io/well-known/revise-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/revise-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/revise-io/hosts/revise-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/revise-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/revise-io/vendors/revise-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/revise-io-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.revise.io
- group: start
  title: ''
  type: Sandbox
  url: https://revise.io/console
- group: operate
  title: ''
  type: ChangeLog
  url: https://revise.io/developer/docs/editor-sdk/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://revise.io/developer/docs/editor-sdk/quickstart
- group: auth
  href: https://artifacts.apis.io/revise-io/security/revise-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/revise-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://revise.io/
- group: docs
  title: ''
  type: Documentation
  url: https://revise.io/sdk
- group: docs
  title: ''
  type: APIReference
  url: https://revise.io/sdk
- group: company
  title: ''
  type: Blog
  url: https://revise.io/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://revise.io/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://revise.io/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://revise.io/terms
- group: operate
  title: ''
  type: Support
  url: https://revise.io/help
coverage:
  checked: '2026-11-23'
  detail: Provider documentation is HTML only and no OpenAPI, GraphQL, AsyncAPI, gRPC or WSDL contracts were found.
  evidence:
  - status: 200
    url: https://revise.io/developer/docs/editor-sdk/introduction
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-23'
description: Revise is a free AI‑powered collaborative document editor that offers real‑time editing, AI‑driven proofreading, rewriting, translation, and format conversion across DOCX, PDF, Markdown and more. Users can import, edit, and export documents while leveraging large language models from OpenAI, Anthropic, Google and others. The platform emphasizes privacy, encrypting data in transit and at rest, and provides SDKs, APIs and integrations for developers.
image: https://revise.io/og.png
json_schemas:
- name: GetApiV1ArtifactsIdResponse
  property_count: 15
  slug: revise-io-get-api-v1-artifacts-id-response
- name: GetApiV1ConvertIdResponse
  property_count: 23
  slug: revise-io-get-api-v1-convert-id-response
- name: GetApiV1PromptIdResponse
  property_count: 23
  slug: revise-io-get-api-v1-prompt-id-response
- name: PostApiV1ConvertRequest
  property_count: 18
  slug: revise-io-post-api-v1-convert-request
- name: PostApiV1ConvertResponse
  property_count: 14
  slug: revise-io-post-api-v1-convert-response
- name: PostApiV1PromptIdCancelResponse
  property_count: 80
  slug: revise-io-post-api-v1-prompt-id-cancel-response
jsonld:
- class_count: 35
  name: Revise Io Context
  property_count: 132
  slug: revise-io-context
layout: provider
modified: '2026-11-23'
name: Revise
nav: Providers
network: true
overview: 'Revise is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Document-Editor, Collaboration, and Privacy.


  The Revise catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Revise''s developer surface includes changelog, authentication, sandbox, getting-started guide, documentation, API reference, engineering blog, and 21 more developer resources.'
plans:
- name: Revise Plans Pricing
  plan_count: 3
  slug: revise-io-plans-pricing
random_paper: 35
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: Revise API Rules
  rule_count: 43
  severity_counts:
    error: 36
    hint: 0
    info: 2
    warn: 5
  slug: revise-io-rules
score:
  band: developing
  composite: 45.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    base: 44.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.97
  coverage:
    artifact_dirs: 24
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 35.7
    developer_ergonomics: 53.5
    discoverability: 75.0
    operational_transparency: 35.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 45.0
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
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
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Revise Authentication
  slug: revise-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Revise Domain Security
  slug: revise-io-domain-security
  summary_line: TLSv1.3 · DMARC
slug: revise-io
tags:
- Company
- Artificial Intelligence
- Document-Editor
- Collaboration
- Privacy
website: https://revise.io/
---
