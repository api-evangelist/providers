---
access_model:
  confidence: high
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
  - rate-limits
  - security
  trial: false
  try_now: true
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 41.7
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Inkfree REST API documented at https://inkfree.app/docs/api/reference/
  name: Inkfree API
  slug: inkfree-api
- baseURL: https://services.softsages.com
  baseurl_source: declared
  description: 'Inkfree API as documented publicly: 32 operations. Contract generated from the documentation by API Evangelist (2026-11-12); not the provider''s own document.'
  name: Inkfree API
  slug: inkfree-app-api
artifact_total: 15
asyncapis:
- description: ''
  name: Inkfree App Webhooks
  slug: inkfree-app-webhooks
common:
- group: other
  href: https://artifacts.apis.io/inkfree-app/capabilities/inkfree-app-capability-edges.yml
  title: Inkfree Business Capability Map
  type: CapabilityMap
  url: capabilities/inkfree-app-capability-edges.yml
- group: operate
  href: https://artifacts.apis.io/inkfree-app/rate-limits/inkfree-app-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/inkfree-app-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/inkfree-app/plans/inkfree-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/inkfree-app-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/inkfree-app/rules/inkfree-app-rules.yml
  title: ''
  type: Spectral
  url: rules/inkfree-app-rules.yml
- group: design
  href: https://artifacts.apis.io/inkfree-app/json-ld/inkfree-app-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/inkfree-app-context.jsonld
- group: design
  href: https://artifacts.apis.io/inkfree-app/vocabulary/inkfree-app-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/inkfree-app-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/inkfree-app/asyncapi/inkfree-app-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/inkfree-app-webhooks.yml
- group: design
  href: https://artifacts.apis.io/inkfree-app/data-model/inkfree-app-data-model.yml
  title: ''
  type: DataModel
  url: data-model/inkfree-app-data-model.yml
- group: design
  href: https://artifacts.apis.io/inkfree-app/conventions/inkfree-app-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/inkfree-app-conventions.yml
- group: design
  href: https://artifacts.apis.io/inkfree-app/conventions/inkfree-app-conventions.yml
  title: ''
  type: Conventions
  url: conventions/inkfree-app-conventions.yml
- group: auth
  href: https://artifacts.apis.io/inkfree-app/authentication/inkfree-app-authentication.yml
  title: ''
  type: Authentication
  url: authentication/inkfree-app-authentication.yml
- group: design
  href: https://artifacts.apis.io/inkfree-app/conformance/inkfree-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/inkfree-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/inkfree-app/llms/inkfree-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/inkfree-app-llms.txt
- group: agent
  href: https://artifacts.apis.io/inkfree-app/well-known/inkfree-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/inkfree-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/inkfree-app/hosts/inkfree-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/inkfree-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/inkfree-app/vendors/inkfree-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/inkfree-app-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://inkfree.app/terms/
- group: operate
  title: ''
  type: Support
  url: https://inkfree.app/help/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.inkfree.app
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://inkfree.app/privacy-policy/
- group: commercial
  title: ''
  type: Pricing
  url: https://inkfree.app/pricing/
- group: start
  title: ''
  type: Login
  url: https://sign.inkfree.app/login
- group: other
  title: ''
  type: Leadership
  url: https://inkfree.app/teams/management/
- group: docs
  title: ''
  type: Documentation
  url: https://inkfree.app/docs/
- group: docs
  title: ''
  type: APIReference
  url: https://inkfree.app/docs/api/reference/
- group: start
  title: ''
  type: GettingStarted
  url: https://inkfree.app/docs/quickstart/
- group: auth
  href: https://artifacts.apis.io/inkfree-app/security/inkfree-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/inkfree-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://inkfree.app/
created: '2026-11-12'
description: Inkfree provides a cloud‑based eSignature platform that enables businesses to send, sign, and manage legally binding documents online. The service supports bulk sending, approval workflows, signing order, in‑person signing, and web‑form integrations. It complies with ESIGN, UETA, and eIDAS, offering AES‑256 encryption, audit trails, and two‑factor authentication. Inkfree serves industries such as real estate, healthcare, financial services, legal, insurance, and more, offering free and paid plans for teams of any size.
image: https://inkfree.app/og/home.webp
json_schemas:
- name: GetApiV1InkfreeEnvelopesResponse
  property_count: 5
  slug: inkfree-app-get-api-v1-inkfree-envelopes-response
- name: GetApiV1InkfreeMeResponse
  property_count: 12
  slug: inkfree-app-get-api-v1-inkfree-me-response
- name: GetApiV1InkfreeSignersResponse
  property_count: 6
  slug: inkfree-app-get-api-v1-inkfree-signers-response
- name: GetApiV1InkfreeWebhooksResponse
  property_count: 7
  slug: inkfree-app-get-api-v1-inkfree-webhooks-response
- name: PostApiV1InkfreeEnvelopesIdSignersEmailDelegateRequest
  property_count: 23
  slug: inkfree-app-post-api-v1-inkfree-envelopes-id-signers-email-delegate-request
- name: PostApiV1InkfreeEnvelopesRequest
  property_count: 6
  slug: inkfree-app-post-api-v1-inkfree-envelopes-request
jsonld:
- class_count: 33
  name: Inkfree App Context
  property_count: 74
  slug: inkfree-app-context
layout: provider
modified: '2026-11-12'
name: Inkfree
nav: Providers
network: true
overview: 'Inkfree is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include E-Signature, Software-as-a-Service, Cloud, and Document Management.


  The Inkfree catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Inkfree''s developer surface includes authentication, support, pricing, documentation, API reference, getting-started guide, and 22 more developer resources.'
plans:
- name: Inkfree Plans Pricing
  plan_count: 4
  slug: inkfree-app-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 1
  name: Inkfree Rate Limits
  slug: inkfree-app-rate-limits
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Inkfree API Rules
  rule_count: 46
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 1
  slug: inkfree-app-rules
score:
  band: developing
  composite: 47.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 46.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.23
  coverage:
    artifact_dirs: 23
    catalog_earned: 77.8
    catalog_earned_first_party: 20.0
    catalog_gap: 37.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 36.8
    developer_ergonomics: 44.2
    discoverability: 66.1
    operational_transparency: 40.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 47.2
  provenance:
    conformance: first-party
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
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/inkfree-app/inkfree-app-2026-12-08T220607.png
security:
- kind: authentication
  name: Inkfree Authentication
  slug: inkfree-app-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Inkfree Domain Security
  slug: inkfree-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: inkfree-app
tags:
- E-Signature
- Software-as-a-Service
- Cloud
- Document Management
website: https://inkfree.app/
---
