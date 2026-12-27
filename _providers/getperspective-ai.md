---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
    consent_identity: signal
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 36.9
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API for Perspective AI providing conversational AI services.
  name: Perspective AI API
  slug: perspective-ai-api
- description: 'Perspective AI API as documented publicly: 2 operations. Contract generated from the documentation by API Evangelist (2026-11-10); not the provider''s own document.'
  name: Perspective AI API
  slug: getperspective-ai-api
artifact_total: 9
asyncapis:
- description: ''
  name: Getperspective Ai Webhooks
  slug: getperspective-ai-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/getperspective-ai/plans/getperspective-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/getperspective-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/getperspective-ai/rules/getperspective-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/getperspective-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/getperspective-ai/json-ld/getperspective-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/getperspective-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/getperspective-ai/vocabulary/getperspective-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/getperspective-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/getperspective-ai/asyncapi/getperspective-ai-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/getperspective-ai-webhooks.yml
- group: design
  href: https://artifacts.apis.io/getperspective-ai/data-model/getperspective-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/getperspective-ai-data-model.yml
- group: operate
  href: https://artifacts.apis.io/getperspective-ai/changelog/getperspective-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/getperspective-ai-changelog.yml
- group: design
  href: https://artifacts.apis.io/getperspective-ai/conformance/getperspective-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/getperspective-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/getperspective-ai/llms/getperspective-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/getperspective-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/getperspective-ai/well-known/getperspective-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/getperspective-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/getperspective-ai/hosts/getperspective-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/getperspective-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/getperspective-ai/vendors/getperspective-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/getperspective-ai-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.getperspective.ai
- group: commercial
  title: ''
  type: TermsOfService
  url: https://getperspective.ai/terms
- group: operate
  title: ''
  type: Support
  url: https://getperspective.ai/templates/teams/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://getperspective.ai/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://getperspective.ai/pricing
- group: start
  title: ''
  type: Login
  url: https://getperspective.ai/signin
- group: docs
  title: ''
  type: Documentation
  url: https://getperspective.ai/docs
- group: operate
  title: ''
  type: ChangeLog
  url: https://getperspective.ai/changelog
- group: company
  title: ''
  type: Blog
  url: https://getperspective.ai/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://getperspective.ai/templates/journey-stages/onboarding
- group: auth
  href: https://artifacts.apis.io/getperspective-ai/security/getperspective-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/getperspective-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://getperspective.ai/
coverage:
  checked: '2026-11-10'
  detail: Documentation is publicly available but provides no machine‑readable OpenAPI, GraphQL, AsyncAPI, gRPC or WSDL contracts.
  evidence:
  - status: 200
    url: https://getperspective.ai/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-10'
description: Perspective AI transforms static web forms into dynamic, AI‑driven conversational experiences that capture structured data, improve qualification rates, and automate workflows. By replacing rigid forms with adaptive chat interfaces, businesses reduce drop‑off, gain richer context, and accelerate lead conversion, all powered by advanced language models and real‑time integration capabilities.
image: https://getperspective.ai/perspectiveai.png
json_schemas:
- name: PostApiV1PerspectiveCreateRequest
  property_count: 2
  slug: getperspective-ai-post-api-v1-perspective-create-request
- name: PostApiV1PerspectiveCreateResponse
  property_count: 10
  slug: getperspective-ai-post-api-v1-perspective-create-response
jsonld:
- class_count: 2
  name: Getperspective Ai Context
  property_count: 12
  slug: getperspective-ai-context
layout: provider
modified: '2026-11-10'
name: Perspective AI
nav: Providers
network: true
overview: 'Perspective AI is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Forms, Conversational AI, Automation, and Data Capture.


  The Perspective AI catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Perspective AI''s developer surface includes changelog, support, pricing, documentation, engineering blog, getting-started guide, and 18 more developer resources.'
plans:
- name: Perspective AI Plans Pricing
  plan_count: 3
  slug: getperspective-ai-plans-pricing
random_paper: 1
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: Perspective AI API Rules
  rule_count: 39
  severity_counts:
    error: 37
    hint: 0
    info: 1
    warn: 1
  slug: getperspective-ai-rules
score:
  band: developing
  composite: 42.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.89
      facet: regulatory
      mean: 17.9
      score: 23.8
      weight: 0.15
    base: 41.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.24
  coverage:
    artifact_dirs: 22
    catalog_earned: 66.8
    catalog_earned_first_party: 12.0
    catalog_gap: 48.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 35.6
    contract_quality: 30.4
    developer_ergonomics: 27.9
    discoverability: 75.0
    operational_transparency: 21.4
  previous_composite: 42.2
  provenance:
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 23.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/getperspective-ai/getperspective-ai-2026-12-08T212141.png
security:
- kind: domain-security
  name: Perspective AI Domain Security
  slug: getperspective-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: getperspective-ai
tags:
- Artificial Intelligence
- Forms
- Conversational AI
- Automation
- Data Capture
website: https://getperspective.ai/
---
