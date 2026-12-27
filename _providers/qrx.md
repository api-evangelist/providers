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
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 44.2
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: The Codes API from QRX — 3 operation(s) for codes.
  name: QRX Codes API
  slug: qrx-codes-api
- description: The QRX API API from QRX — 1 operation(s) for qrx api.
  name: QRX QRX API
  slug: qrx-qrx-api-api
artifact_total: 12
common:
- group: agent
  href: https://artifacts.apis.io/qrx/mcp/qrx-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/qrx-hosted-mcp.yml
- group: other
  href: https://artifacts.apis.io/qrx/vendors/qrx-vendors.yml
  title: ''
  type: Vendors
  url: vendors/qrx-vendors.yml
- group: commercial
  href: https://artifacts.apis.io/qrx/plans/qrx-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/qrx-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/qrx/rules/qrx-rules.yml
  title: ''
  type: Spectral
  url: rules/qrx-rules.yml
- group: design
  href: https://artifacts.apis.io/qrx/json-ld/qrx-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/qrx-context.jsonld
- group: design
  href: https://artifacts.apis.io/qrx/vocabulary/qrx-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/qrx-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/qrx/data-model/qrx-data-model.yml
  title: ''
  type: DataModel
  url: data-model/qrx-data-model.yml
- group: design
  href: https://artifacts.apis.io/qrx/conformance/qrx-conformance.yml
  title: ''
  type: Conformance
  url: conformance/qrx-conformance.yml
- group: agent
  href: https://artifacts.apis.io/qrx/llms/qrx-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/qrx-llms.txt
- group: agent
  href: https://artifacts.apis.io/qrx/well-known/qrx-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/qrx-well-known.yml
- group: other
  href: https://artifacts.apis.io/qrx/hosts/qrx-hosts.yml
  title: ''
  type: Hosts
  url: hosts/qrx-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://qrx.codes/terms
- group: operate
  title: ''
  type: Support
  url: https://qrx.codes/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://qrx.codes/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://qrx.codes/pricing
- group: docs
  title: ''
  type: APIReference
  url: https://qrx.codes/llms.txt
- group: auth
  href: https://artifacts.apis.io/qrx/security/qrx-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/qrx-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://qrx.codes
- group: docs
  title: ''
  type: Documentation
  url: https://qrx.codes/developers
- group: commercial
  href: https://artifacts.apis.io/qrx/terms/qrx-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/qrx-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/qrx/privacy/qrx-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/qrx-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/qrx/eligibility/qrx-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/qrx-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/qrx/data-license/qrx-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/qrx-data-license.yml
coverage:
  checked: '2026-10-11'
  detail: QRX website returns a JavaScript shell that prevents automated fetching of documentation.
  evidence:
  - status: 200
    url: https://qrx.com
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-11'
description: QRX provides an artistic QR code generation service powered by AI, allowing users to create visually appealing, scannable QR codes from textual prompts and destination URLs. The platform offers free and paid plans, API access for developers, and tools for customizing code appearance, with features like link redirection, Wi‑Fi codes, and post‑print updates.
image: https://qrx.codes/images/qrx-share.png
json_schemas:
- name: GetV1CodesIdResponse
  property_count: 14
  slug: qrx-get-v1-codes-id-response
- name: GetV1V1IdResponse
  property_count: 3
  slug: qrx-get-v1-v1-id-response
- name: PatchV1CodesIdRequest
  property_count: 1
  slug: qrx-patch-v1-codes-id-request
- name: PatchV1CodesIdResponse
  property_count: 14
  slug: qrx-patch-v1-codes-id-response
- name: PostV1CodesIdReportRequest
  property_count: 1
  slug: qrx-post-v1-codes-id-report-request
- name: PostV1CodesIdReportResponse
  property_count: 3
  slug: qrx-post-v1-codes-id-report-response
jsonld:
- class_count: 7
  name: Qrx Context
  property_count: 20
  slug: qrx-context
layout: provider
modified: '2026-10-11'
name: QRX
nav: Providers
network: true
overview: 'QRX is listed with 2 APIs on the [APIs.io](https://apis.io/) network: Codes API and QRX API. Tagged areas include Company, QR Codes, Artificial Intelligence, and Art.


  The QRX catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  QRX''s developer surface includes support, pricing, API reference, documentation, and 19 more developer resources.'
plans:
- name: QRX Plans Pricing
  plan_count: 2
  slug: qrx-plans-pricing
random_paper: 27
rules:
- authorship: generated
  effective_rule_count: 53
  extends:
  - spectral:oas
  name: QRX API Rules
  rule_count: 12
  severity_counts:
    error: 10
    hint: 0
    info: 1
    warn: 1
  slug: qrx-rules
score:
  band: thin
  composite: 32.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.66
      facet: regulatory
      mean: 15.1
      score: 19.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 32.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.32
  coverage:
    artifact_dirs: 22
    catalog_earned: 60.8
    catalog_earned_first_party: 8.0
    catalog_gap: 54.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 55.3
    contract_governance: 35.6
    contract_quality: 28.1
    developer_ergonomics: 20.9
    discoverability: 58.3
    operational_transparency: 0.0
  previous_composite: 32.3
  provenance:
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 3
      marker_coverage: 100.0
      total: 3
    mcp: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/qrx/qrx-2026-11-03T141809.png
security:
- kind: domain-security
  name: QRX Domain Security
  slug: qrx-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: qrx
tags:
- Company
- QR Codes
- Artificial Intelligence
- Art
website: https://qrx.codes
---
