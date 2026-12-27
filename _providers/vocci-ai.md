---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: platform
    auth_clarity: served
    cli: na
    consent_identity: false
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 27.6
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API for Vocci Ring AI services as described in the developer portal.
  name: Vocci AI API
  slug: vocci-ai-api-2
- description: Vocci Ring API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-28); not the provider's own document.
  name: Vocci Ring API
  slug: vocci-ai-api
artifact_total: 8
asyncapis:
- description: ''
  name: Vocci Ai Webhooks
  slug: vocci-ai-webhooks
common:
- group: design
  href: https://artifacts.apis.io/vocci-ai/rules/vocci-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/vocci-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/vocci-ai/json-ld/vocci-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/vocci-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/vocci-ai/vocabulary/vocci-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/vocci-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/vocci-ai/asyncapi/vocci-ai-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/vocci-ai-webhooks.yml
- group: design
  href: https://artifacts.apis.io/vocci-ai/data-model/vocci-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/vocci-ai-data-model.yml
- group: operate
  href: https://artifacts.apis.io/vocci-ai/changelog/vocci-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/vocci-ai-changelog.yml
- group: auth
  href: https://artifacts.apis.io/vocci-ai/authentication/vocci-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/vocci-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/vocci-ai/conformance/vocci-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/vocci-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/vocci-ai/llms/vocci-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vocci-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/vocci-ai/well-known/vocci-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/vocci-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/vocci-ai/hosts/vocci-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/vocci-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/vocci-ai/vendors/vocci-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/vocci-ai-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.vocci.ai/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://vocci.ai/policies/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://support.vocci.ai/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://vocci.ai/policies/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://vocci.ai/blogs/news
- group: start
  title: ''
  type: DeveloperPortal
  url: https://vocci.ai/pages/developer
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.vocci.ai/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.vocci.ai/users/quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://docs.vocci.ai/
- group: auth
  href: https://artifacts.apis.io/vocci-ai/security/vocci-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vocci-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://vocci.ai/
coverage:
  checked: '2026-11-28'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC or WSDL contracts were found on any discovered host.
  evidence:
  - status: 404
    url: https://docs.vocci.ai/openapi.json
  - status: 0
    url: https://api.vocci.ai/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-28'
description: Vocci Ring is an AI‑powered note‑taking ring that captures meeting context, generates transcripts and summaries, and integrates with AI agents and workflows. The device combines hardware and cloud AI to help users record ideas hands‑free, organize them, and share insights across platforms, targeting professionals, students, and creators seeking seamless knowledge capture.
image: https://cdn.shopify.com/oxygen-v2/62912/180622/369287/5225057/assets/hero-desk-BTkIFpm5.jpg
json_schemas:
- name: PostYourPathRequest
  property_count: 12
  slug: vocci-ai-post-your-path-request
jsonld:
- class_count: 1
  name: Vocci Ai Context
  property_count: 12
  slug: vocci-ai-context
layout: provider
modified: '2026-11-28'
name: Vocci Ring
nav: Providers
network: true
overview: 'Vocci Ring is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include AI Wearable, Note Taking, Meeting Capture, Developer Tools, and Privacy.


  The Vocci Ring catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Vocci Ring''s developer surface includes changelog, authentication, support, getting-started guide, documentation, and 18 more developer resources.'
random_paper: 19
rules:
- authorship: generated
  effective_rule_count: 69
  extends:
  - spectral:oas
  name: Vocci Ring API Rules
  rule_count: 28
  severity_counts:
    error: 26
    hint: 0
    info: 1
    warn: 1
  slug: vocci-ai-rules
score:
  band: thin
  composite: 34.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.39
      facet: regulatory
      mean: 15.1
      score: 24.4
      weight: 0.15
    base: 32.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.11
  coverage:
    artifact_dirs: 20
    catalog_earned: 51.2
    catalog_earned_first_party: 0.0
    catalog_gap: 63.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 22.0
    contract_quality: 26.8
    developer_ergonomics: 46.5
    discoverability: 66.1
    operational_transparency: 21.4
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 34.1
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Vocci Ring Authentication
  slug: vocci-ai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Vocci Ring Domain Security
  slug: vocci-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: vocci-ai
tags:
- AI Wearable
- Note Taking
- Meeting Capture
- Developer Tools
- Privacy
website: https://vocci.ai/
---
