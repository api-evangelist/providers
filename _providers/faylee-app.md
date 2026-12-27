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
  band_gated_from: agent-native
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
  score: 39.5
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API for Faylee bug‑reporting tool, documented at the developer docs.
  name: Faylee API
  slug: faylee-api
- baseURL: https://app.faylee.app
  baseurl_source: declared
  description: 'Faylee API as documented publicly: 44 operations. Contract generated from the documentation by API Evangelist (2026-11-07); not the provider''s own document.'
  name: Faylee API
  slug: faylee-app-api
artifact_total: 14
asyncapis:
- description: ''
  name: Faylee App Webhooks
  slug: faylee-app-webhooks
common:
- group: other
  href: https://artifacts.apis.io/faylee-app/capabilities/faylee-app-capability-edges.yml
  title: Faylee Business Capability Map
  type: CapabilityMap
  url: capabilities/faylee-app-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/faylee-app/plans/faylee-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/faylee-app-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/faylee-app/rules/faylee-app-rules.yml
  title: ''
  type: Spectral
  url: rules/faylee-app-rules.yml
- group: design
  href: https://artifacts.apis.io/faylee-app/json-ld/faylee-app-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/faylee-app-context.jsonld
- group: design
  href: https://artifacts.apis.io/faylee-app/vocabulary/faylee-app-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/faylee-app-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/faylee-app/asyncapi/faylee-app-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/faylee-app-webhooks.yml
- group: design
  href: https://artifacts.apis.io/faylee-app/data-model/faylee-app-data-model.yml
  title: ''
  type: DataModel
  url: data-model/faylee-app-data-model.yml
- group: design
  href: https://artifacts.apis.io/faylee-app/conformance/faylee-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/faylee-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/faylee-app/llms/faylee-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/faylee-app-llms.txt
- group: auth
  href: https://artifacts.apis.io/faylee-app/well-known/faylee-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/faylee-app-security.txt
- group: agent
  href: https://artifacts.apis.io/faylee-app/well-known/faylee-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/faylee-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/faylee-app/hosts/faylee-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/faylee-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/faylee-app/vendors/faylee-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/faylee-app-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://faylee.app/terms
- group: operate
  title: ''
  type: Support
  url: https://faylee.app/support
- group: auth
  title: ''
  type: Security
  url: https://faylee.app/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://faylee.app/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://faylee.app/pricing
- group: start
  title: ''
  type: Login
  url: https://app.faylee.app/users/sign-in
- group: docs
  title: ''
  type: Documentation
  url: https://faylee.app/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://faylee.app/docs/getting-started/first-report
- group: auth
  href: https://artifacts.apis.io/faylee-app/security/faylee-app-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/faylee-app-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/faylee-app/security/faylee-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/faylee-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://faylee.app/
coverage:
  checked: '2026-11-07'
  detail: Documentation pages exist but no machine‑readable OpenAPI, GraphQL, or AsyncAPI spec is published.
  evidence:
  - status: 200
    url: https://faylee.app/docs/api/overview.md
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-07'
description: Faylee is a bug‑reporting tool for web applications, developed by Firefight Labs. It captures video, screenshots, console logs, network requests with headers and bodies, and the user’s steps, packaging everything into a single shareable link. Developers and AI coding agents can open the link to view the full context of a bug, facilitating faster debugging and fixing. Faylee offers a free tier for up to three members and thirty recordings per month, with paid plans for teams and enterprises. The service includes a Chrome‑based extension, a REST API, MCP server integration, and various free developer tools such as a HAR viewer, JWT decoder, and browser info utility.
image: https://faylee.app/og-home.png
json_schemas:
- name: GetApiV1RecordingsV1Stgxr8ZFramesResponse
  property_count: 7
  slug: faylee-app-get-api-v1-recordings-v1-stgxr8-zframes-response
- name: GetOembedResponse
  property_count: 11
  slug: faylee-app-get-oembed-response
- name: GetRecordingsIdFramesResponse
  property_count: 7
  slug: faylee-app-get-recordings-id-frames-response
- name: PostApiV1RecordingsV1Stgxr8ZAttachmentsRequest
  property_count: 3
  slug: faylee-app-post-api-v1-recordings-v1-stgxr8-zattachments-request
- name: PostApiV1RecordingsV1Stgxr8ZIssuesRequest
  property_count: 6
  slug: faylee-app-post-api-v1-recordings-v1-stgxr8-zissues-request
- name: PostRecordingsIdIssuesRequest
  property_count: 6
  slug: faylee-app-post-recordings-id-issues-request
jsonld:
- class_count: 35
  name: Faylee App Context
  property_count: 76
  slug: faylee-app-context
layout: provider
modified: '2026-11-07'
name: Faylee
nav: Providers
network: true
overview: 'Faylee is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Bug Reporting, Developer Tools, Integration, and Coding Agents.


  The Faylee catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Faylee''s developer surface includes support, pricing, documentation, getting-started guide, and 20 more developer resources.'
plans:
- name: Faylee Plans Pricing
  plan_count: 3
  slug: faylee-app-plans-pricing
random_paper: 36
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: Faylee API Rules
  rule_count: 41
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 2
  slug: faylee-app-rules
score:
  band: developing
  composite: 40.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.21
      facet: regulatory
      mean: 15.1
      score: 29.8
      weight: 0.15
    base: 38.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.29
  coverage:
    artifact_dirs: 19
    catalog_earned: 64.8
    catalog_earned_first_party: 12.0
    catalog_gap: 50.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 36.8
    developer_ergonomics: 25.6
    discoverability: 66.1
    operational_transparency: 16.7
  previous_composite: 40.3
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Faylee Domain Security
  slug: faylee-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Faylee Vulnerability Disclosure
  slug: faylee-app-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: faylee-app
tags:
- Bug Reporting
- Developer Tools
- Integration
- Coding Agents
website: https://faylee.app/
---
