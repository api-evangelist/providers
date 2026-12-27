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
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: derived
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
  score: 33.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://app.getsendframe.com/api/v1
  baseurl_source: declared
  description: 'SendFrame API as documented publicly: 26 operations. Contract generated from the documentation by API Evangelist (2026-11-10); not the provider''s own document.'
  name: SendFrame API
  slug: getsendframe-com-api
artifact_total: 11
common:
- group: commercial
  href: https://artifacts.apis.io/getsendframe-com/plans/getsendframe-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/getsendframe-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/getsendframe-com/rules/getsendframe-com-rules.yml
  title: ''
  type: Spectral
  url: rules/getsendframe-com-rules.yml
- group: design
  href: https://artifacts.apis.io/getsendframe-com/json-ld/getsendframe-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/getsendframe-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/getsendframe-com/vocabulary/getsendframe-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/getsendframe-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/getsendframe-com/data-model/getsendframe-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/getsendframe-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/getsendframe-com/conventions/getsendframe-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/getsendframe-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/getsendframe-com/conventions/getsendframe-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/getsendframe-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/getsendframe-com/conformance/getsendframe-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/getsendframe-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/getsendframe-com/well-known/getsendframe-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/getsendframe-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/getsendframe-com/hosts/getsendframe-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/getsendframe-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/getsendframe-com/vendors/getsendframe-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/getsendframe-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/getsendframe-com/security/getsendframe-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/getsendframe-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://getsendframe.com/
- group: docs
  title: ''
  type: Docs
  url: https://docs.getsendframe.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.getsendframe.com/api
- group: commercial
  title: ''
  type: Pricing
  url: https://getsendframe.com/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://getsendframe.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://getsendframe.com/terms
- group: auth
  title: ''
  type: Security
  url: https://getsendframe.com/security
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://app.getsendframe.com/mcp
  - status: 200
    url: https://getsendframe.com/
  reason: partner-login
  state: gated
created: '2026-11-10'
description: SendFrame provides a review layer for AI‑generated content before it is sent to customers. It lets you see exactly what recipients will receive, remove unintended material, and enforce email verification. No public links are ever exposed, ensuring secure, controlled communication. The platform integrates with tools like Gamma, Claude, and Copilot, offering a REST API and MCP server on all plans, including a free tier.
image: https://getsendframe.com/og.png
json_schemas:
- name: GetSharesIdRecipientsRecipientidResponse
  property_count: 2
  slug: getsendframe-com-get-shares-id-recipients-recipientid-response
- name: GetSharesIdResponse
  property_count: 3
  slug: getsendframe-com-get-shares-id-response
- name: PostArtifactsIdShareRequest
  property_count: 4
  slug: getsendframe-com-post-artifacts-id-share-request
- name: PostArtifactsRequest
  property_count: 2
  slug: getsendframe-com-post-artifacts-request
- name: PostRecipientsIdEraseResponse
  property_count: 2
  slug: getsendframe-com-post-recipients-id-erase-response
- name: PostSharesIdRecipientsRequest
  property_count: 2
  slug: getsendframe-com-post-shares-id-recipients-request
jsonld:
- class_count: 13
  name: Getsendframe Com Context
  property_count: 16
  slug: getsendframe-com-context
layout: provider
modified: '2026-11-10'
name: SendFrame
nav: Providers
network: true
overview: 'SendFrame is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Content Review, Email Security, Software-as-a-Service, and Productivity.


  The SendFrame catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  SendFrame''s developer surface includes API reference, pricing, and 17 more developer resources.'
plans:
- name: SendFrame Plans Pricing
  plan_count: 4
  slug: getsendframe-com-plans-pricing
random_paper: 33
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: SendFrame API Rules
  rule_count: 39
  severity_counts:
    error: 36
    hint: 0
    info: 1
    warn: 2
  slug: getsendframe-com-rules
score:
  band: thin
  composite: 30.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.28
      facet: regulatory
      mean: 15.1
      score: 23.6
      weight: 0.15
    base: 29.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.28
  coverage:
    artifact_dirs: 20
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 27.6
    developer_ergonomics: 7.0
    discoverability: 66.1
    operational_transparency: 9.5
  previous_composite: 30.3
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
    score: 23.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/getsendframe-com/getsendframe-com-2026-12-08T212201.png
security:
- kind: domain-security
  name: SendFrame Domain Security
  slug: getsendframe-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: getsendframe-com
tags:
- Artificial Intelligence
- Content Review
- Email Security
- Software-as-a-Service
- Productivity
- Company
website: https://getsendframe.com/
---
