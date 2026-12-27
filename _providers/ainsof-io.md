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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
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
  score: 27.9
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: MCP JSON-RPC API providing music catalog and licensing operations.
  name: AINSOF MCP
  slug: ainsof-mcp
- baseURL: https://mcp.ainsof.io
  baseurl_source: declared
  description: 'AINSOF API as documented publicly: 10 operations. Contract generated from the documentation by API Evangelist (2026-11-01); not the provider''s own document.'
  name: AINSOF API
  slug: ainsof-io-api
artifact_total: 14
common:
- group: other
  href: https://artifacts.apis.io/ainsof-io/capabilities/ainsof-io-capability-edges.yml
  title: AINSOF Business Capability Map
  type: CapabilityMap
  url: capabilities/ainsof-io-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/ainsof-io/plans/ainsof-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ainsof-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/ainsof-io/rules/ainsof-io-rules.yml
  title: ''
  type: Spectral
  url: rules/ainsof-io-rules.yml
- group: design
  href: https://artifacts.apis.io/ainsof-io/json-ld/ainsof-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ainsof-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/ainsof-io/vocabulary/ainsof-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ainsof-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/ainsof-io/data-model/ainsof-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ainsof-io-data-model.yml
- group: auth
  href: https://artifacts.apis.io/ainsof-io/authentication/ainsof-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ainsof-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/ainsof-io/conformance/ainsof-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ainsof-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ainsof-io/llms/ainsof-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ainsof-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/ainsof-io/well-known/ainsof-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ainsof-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/ainsof-io/hosts/ainsof-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ainsof-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/ainsof-io/vendors/ainsof-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ainsof-io-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://ainsof.io/docs/get-started/
- group: auth
  href: https://artifacts.apis.io/ainsof-io/security/ainsof-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ainsof-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ainsof.io/
- group: docs
  title: ''
  type: Documentation
  url: https://ainsof.io/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://ainsof.io/docs/api-reference/
- group: commercial
  title: ''
  type: Pricing
  url: https://ainsof.io/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ainsof.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ainsof.io/privacy
- group: company
  title: ''
  type: Blog
  url: https://ainsof.io/blog/
- group: operate
  title: ''
  type: Support
  url: https://ainsof.io/help
- group: commercial
  href: https://artifacts.apis.io/ainsof-io/terms/ainsof-io-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ainsof-io-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ainsof-io/privacy/ainsof-io-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ainsof-io-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/ainsof-io/eligibility/ainsof-io-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ainsof-io-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/ainsof-io/ai-preferences/ainsof-io-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/ainsof-io-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/ainsof-io/data-license/ainsof-io-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/ainsof-io-data-license.yml
coverage:
  checked: '2026-11-01'
  detail: API reference page is HTML rendered without a machine‑readable OpenAPI or other contract.
  evidence:
  - status: 200
    url: https://ainsof.io/docs/api-reference/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-01'
description: AINSOF provides AI‑enhanced music search, licensing, and scoring tools for creators, agencies, and developers. Their platform offers a searchable catalog of licensed tracks, sound effects, and stems, plus an MCP API that supports both REST and JSON‑RPC interfaces for integration into applications, video workflows, and AI agents. The service includes a developer portal, pricing plans, documentation, and support resources, enabling users to quickly obtain API keys and start building music‑powered experiences.
image: https://ainsof.io/og-v2.jpg
json_schemas:
- name: PostCreateResponse
  property_count: 9
  slug: ainsof-io-post-create-response
- name: PostCutResponse
  property_count: 13
  slug: ainsof-io-post-cut-response
- name: PostFindResponse
  property_count: 9
  slug: ainsof-io-post-find-response
- name: PostMixRequest
  property_count: 11
  slug: ainsof-io-post-mix-request
- name: PostMixResponse
  property_count: 9
  slug: ainsof-io-post-mix-response
- name: PutResponse
  property_count: 5
  slug: ainsof-io-put-response
jsonld:
- class_count: 19
  name: Ainsof Io Context
  property_count: 67
  slug: ainsof-io-context
layout: provider
mcp_servers:
- description: AINSOF MCP server (Streamable HTTP, no key). An anonymous initialize answered HTTP 200 on 2026-11-14 (protocolVersion 2025-06-18) at the root and at /mcp. Reported by the provider (ainsof-io#1, roadma
  name: AINSOF MCP Server
  slug: ainsof-io
modified: '2026-11-01'
name: AINSOF
nav: Providers
network: true
overview: 'AINSOF is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Music, Artificial Intelligence, Licensing, and Media.


  The AINSOF catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  AINSOF''s developer surface includes authentication, getting-started guide, documentation, API reference, pricing, engineering blog, support, and 20 more developer resources.'
plans:
- name: AINSOF Plans Pricing
  plan_count: 4
  slug: ainsof-io-plans-pricing
random_paper: 21
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: AINSOF API Rules
  rule_count: 42
  severity_counts:
    error: 38
    hint: 0
    info: 2
    warn: 2
  slug: ainsof-io-rules
score:
  band: developing
  composite: 40.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    base: 40.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.89
  coverage:
    artifact_dirs: 28
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 22.0
    contract_quality: 30.0
    developer_ergonomics: 46.5
    discoverability: 66.7
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 40.9
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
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
screenshot: https://apis.io/screenshots/ainsof-io/ainsof-io-2026-12-08T092225.png
security:
- kind: authentication
  name: AINSOF Authentication
  slug: ainsof-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: AINSOF Domain Security
  slug: ainsof-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
slug: ainsof-io
tags:
- Music
- Artificial Intelligence
- Licensing
- Media
website: https://ainsof.io/
---
