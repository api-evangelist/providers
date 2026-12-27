---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 65.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: XipSign Agentic Access
  operation_count: 13
  slug: xipsign-com-agentic-access
  summary_line: 13 operations · 8 acting
api_count: 1
apis:
- baseURL: https://api.xipsign.com
  baseurl_source: declared
  description: 'REST API for XipSign envelopes: create, list, search and retrieve envelopes, retrieve sealed copies, void, create signing sessions, create envelopes from templates, create drafts, convert documents to'
  name: XipSign API
  slug: xipsign-api
artifact_total: 14
asyncapis:
- description: ''
  name: Xipsign Com Webhooks
  slug: xipsign-com-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/xipsign-com/agentic-access/xipsign-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/xipsign-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/xipsign-com/plans/xipsign-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/xipsign-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/xipsign-com/rules/xipsign-com-rules.yml
  title: ''
  type: Spectral
  url: rules/xipsign-com-rules.yml
- group: design
  href: https://artifacts.apis.io/xipsign-com/json-ld/xipsign-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/xipsign-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/xipsign-com/vocabulary/xipsign-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/xipsign-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/xipsign-com/asyncapi/xipsign-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/xipsign-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/xipsign-com/data-model/xipsign-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/xipsign-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/xipsign-com/conventions/xipsign-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/xipsign-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/xipsign-com/conventions/xipsign-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/xipsign-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/xipsign-com/errors/xipsign-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/xipsign-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/xipsign-com/conformance/xipsign-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/xipsign-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/xipsign-com/well-known/xipsign-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/xipsign-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/xipsign-com/hosts/xipsign-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/xipsign-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/xipsign-com/vendors/xipsign-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/xipsign-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/xipsign-com/authentication/xipsign-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/xipsign-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/xipsign-com/security/xipsign-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/xipsign-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://xipsign.com
- group: docs
  title: ''
  type: Documentation
  url: https://developer.xipsign.com/docs/quickstart
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://xipsign.com/legal/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://xipsign.com/legal/terms
- group: start
  title: ''
  type: SignUp
  url: https://backend.xipsign.com/app/sign-in
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.xipsign.com/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://xipsign.com
created: '2026-12-17'
description: 'XipSign is an electronic signature service from XipHub Inc.: send a document, get it signed on any phone with no signer account, with every step kept on the record. Its REST API at api.xipsign.com creates and searches envelopes, creates envelopes from templates and drafts, opens embedded signing sessions, voids envelopes, returns sealed copies, converts documents to PDF and manages webhooks.'
json_schemas:
- name: CreateEnvelopeFromTemplate
  property_count: 3
  slug: xipsign-com-create-envelope-from-template
- name: CreateEnvelope
  property_count: 6
  slug: xipsign-com-create-envelope
- name: EnvelopeCreated
  property_count: 6
  slug: xipsign-com-envelope-created
- name: EnvelopePage
  property_count: 4
  slug: xipsign-com-envelope-page
- name: Envelope
  property_count: 10
  slug: xipsign-com-envelope
- name: SealedCopyDownload
  property_count: 5
  slug: xipsign-com-sealed-copy-download
jsonld:
- class_count: 20
  name: Xipsign Com Context
  property_count: 40
  slug: xipsign-com-context
layout: provider
modified: '2026-12-17'
name: XipSign
nav: Providers
network: true
overview: 'XipSign publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network. Tagged areas include Company, E-Signature, Documents, Envelopes, and Webhook.


  The XipSign catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  XipSign''s developer surface includes authentication, documentation, signup flow, pricing, and 19 more developer resources.'
plans:
- name: XipSign Plans Pricing
  plan_count: 5
  slug: xipsign-com-plans-pricing
random_paper: 14
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: XipSign API Rules
  rule_count: 50
  severity_counts:
    error: 48
    hint: 0
    info: 1
    warn: 1
  slug: xipsign-com-rules
score:
  band: developing
  composite: 46.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.59
      facet: regulatory
      mean: 15.1
      score: 19.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 46.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.72
  coverage:
    artifact_dirs: 20
    catalog_earned: 72.8
    catalog_earned_first_party: 12.0
    catalog_gap: 42.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 74.6
    developer_ergonomics: 30.2
    discoverability: 62.5
    operational_transparency: 7.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 46.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: XipSign Authentication
  slug: xipsign-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: XipSign Domain Security
  slug: xipsign-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: xipsign-com
tags:
- Company
- E-Signature
- Documents
- Envelopes
- Webhook
website: https://xipsign.com
---
