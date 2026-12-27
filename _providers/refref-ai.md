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
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: mostly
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: RefRef API for referral, affiliate, and loyalty platform.
  name: RefRef API
  slug: refref-api
- baseURL: https://api.refref.ai
  baseurl_source: declared
  description: 'RefRef API as documented publicly: 58 operations. Contract generated from the documentation by API Evangelist (2026-11-23); not the provider''s own document.'
  name: RefRef API
  slug: refref-ai-api
artifact_total: 12
asyncapis:
- description: ''
  name: Refref Ai Webhooks
  slug: refref-ai-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/refref-ai/plans/refref-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/refref-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/refref-ai/rules/refref-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/refref-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/refref-ai/json-ld/refref-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/refref-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/refref-ai/vocabulary/refref-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/refref-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/refref-ai/asyncapi/refref-ai-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/refref-ai-webhooks.yml
- group: design
  href: https://artifacts.apis.io/refref-ai/data-model/refref-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/refref-ai-data-model.yml
- group: operate
  href: https://artifacts.apis.io/refref-ai/changelog/refref-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/refref-ai-changelog.yml
- group: auth
  href: https://artifacts.apis.io/refref-ai/authentication/refref-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/refref-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/refref-ai/conformance/refref-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/refref-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/refref-ai/llms/refref-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/refref-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/refref-ai/hosts/refref-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/refref-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/refref-ai/vendors/refref-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/refref-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/refref-ai/security/refref-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/refref-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://refref.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://refref.ai/guides
- group: commercial
  title: ''
  type: Pricing
  url: https://refref.ai/pricing
- group: company
  title: ''
  type: Blog
  url: https://refref.ai/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://refref.ai/changelog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://refref.ai/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://refref.ai/terms
coverage:
  checked: '2026-11-23'
  detail: The provider's OpenAPI spec at https://api.refref.ai/openapi references a localhost server and lacks ownership evidence.
  evidence:
  - status: 200
    url: https://api.refref.ai/openapi
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-22'
description: RefRef is an open‑source referral, affiliate, and loyalty platform that enables businesses to run referral, affiliate, and loyalty programs. It provides a sandbox and live environment, integrates with billing providers, and offers customizable reward rules. The platform is free, self‑hosted, and designed to reduce customer acquisition costs while increasing lifetime value through community‑driven growth.
image: https://refref.ai/og/image.png
json_schemas:
- name: GetHealthResponse
  property_count: 3
  slug: refref-ai-get-health-response
- name: GetV1EventsStringResponse
  property_count: 2
  slug: refref-ai-get-v1-events-string-response
- name: PostV1ProgramsStringEndRequest
  property_count: 1
  slug: refref-ai-post-v1-programs-string-end-request
- name: PostV1ProgramsStringEndResponse
  property_count: 2
  slug: refref-ai-post-v1-programs-string-end-response
jsonld:
- class_count: 4
  name: Refref Ai Context
  property_count: 6
  slug: refref-ai-context
layout: provider
modified: '2026-11-22'
name: RefRef
nav: Providers
network: true
overview: 'RefRef is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Referrals, Affiliates, Loyalty, Open Source, and Software-as-a-Service.


  The RefRef catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  RefRef''s developer surface includes changelog, authentication, documentation, pricing, engineering blog, and 15 more developer resources.'
plans:
- name: RefRef Plans Pricing
  plan_count: 2
  slug: refref-ai-plans-pricing
random_paper: 1
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: RefRef API Rules
  rule_count: 46
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 1
  slug: refref-ai-rules
score:
  band: thin
  composite: 33.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    base: 32.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.0
  coverage:
    artifact_dirs: 22
    catalog_earned: 59.8
    catalog_earned_first_party: 8.0
    catalog_gap: 55.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 29.7
    developer_ergonomics: 23.3
    discoverability: 64.3
    operational_transparency: 21.4
  previous_composite: 33.0
  provenance:
    conformance: derived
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
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: RefRef Authentication
  slug: refref-ai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: RefRef Domain Security
  slug: refref-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: refref-ai
tags:
- Referrals
- Affiliates
- Loyalty
- Open Source
- Software-as-a-Service
website: https://refref.ai/
---
