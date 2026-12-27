---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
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
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 53.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: Precleared Agentic Access
  operation_count: 14
  slug: precleared-dev-agentic-access
  summary_line: 14 operations · 8 acting
api_count: 1
apis:
- baseURL: https://precleared.dev
  baseurl_source: declared
  description: The Agent API from Precleared — 1 operation(s) for agent.
  name: Precleared Agent API
  slug: precleared-dev-agent-api
- baseURL: https://precleared.dev
  baseurl_source: declared
  description: The Check API from Precleared — 1 operation(s) for check.
  name: Precleared Check API
  slug: precleared-dev-check-api
- baseURL: https://precleared.dev
  baseurl_source: declared
  description: The Checkout API from Precleared — 1 operation(s) for checkout.
  name: Precleared Checkout API
  slug: precleared-dev-checkout-api
- baseURL: https://precleared.dev
  baseurl_source: declared
  description: The Gate API from Precleared — 1 operation(s) for gate.
  name: Precleared Gate API
  slug: precleared-dev-gate-api
- baseURL: https://precleared.dev
  baseurl_source: declared
  description: The Health API from Precleared — 1 operation(s) for health.
  name: Precleared Health API
  slug: precleared-dev-health-api
- baseURL: https://precleared.dev
  baseurl_source: declared
  description: The Hooks API from Precleared — 2 operation(s) for hooks.
  name: Precleared Hooks API
  slug: precleared-dev-hooks-api
- baseURL: https://precleared.dev
  baseurl_source: declared
  description: The Key API from Precleared — 1 operation(s) for key.
  name: Precleared Key API
  slug: precleared-dev-key-api
- baseURL: https://precleared.dev
  baseurl_source: declared
  description: The Keys API from Precleared — 1 operation(s) for keys.
  name: Precleared Keys API
  slug: precleared-dev-keys-api
- baseURL: https://precleared.dev
  baseurl_source: declared
  description: The Pay API from Precleared — 1 operation(s) for pay.
  name: Precleared Pay API
  slug: precleared-dev-pay-api
- baseURL: https://precleared.dev
  baseurl_source: declared
  description: The Public Key API from Precleared — 1 operation(s) for public key.
  name: Precleared Public Key API
  slug: precleared-dev-public-key-api
- baseURL: https://precleared.dev
  baseurl_source: declared
  description: The Receipt API from Precleared — 1 operation(s) for receipt.
  name: Precleared Receipt API
  slug: precleared-dev-receipt-api
- baseURL: https://precleared.dev
  baseurl_source: declared
  description: The Rules API from Precleared — 1 operation(s) for rules.
  name: Precleared Rules API
  slug: precleared-dev-rules-api
artifact_total: 20
common:
- group: other
  href: https://artifacts.apis.io/precleared-dev/capabilities/precleared-dev-capability-edges.yml
  title: Precleared Business Capability Map
  type: CapabilityMap
  url: capabilities/precleared-dev-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/precleared-dev/agentic-access/precleared-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/precleared-dev-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/precleared-dev/plans/precleared-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/precleared-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/precleared-dev/rules/precleared-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/precleared-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/precleared-dev/json-ld/precleared-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/precleared-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/precleared-dev/vocabulary/precleared-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/precleared-dev-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/precleared-dev/data-model/precleared-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/precleared-dev-data-model.yml
- group: design
  href: https://artifacts.apis.io/precleared-dev/errors/precleared-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/precleared-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/precleared-dev/conformance/precleared-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/precleared-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/precleared-dev/llms/precleared-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/precleared-dev-llms.txt
- group: other
  href: https://artifacts.apis.io/precleared-dev/a2a/precleared-dev-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/precleared-dev-a2a.yml
- group: agent
  href: https://artifacts.apis.io/precleared-dev/well-known/precleared-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/precleared-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/precleared-dev/hosts/precleared-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/precleared-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/precleared-dev/vendors/precleared-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/precleared-dev-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://precleared.dev/support
- group: auth
  title: ''
  type: Security
  url: https://precleared.dev/security
- group: auth
  href: https://artifacts.apis.io/precleared-dev/authentication/precleared-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/precleared-dev-authentication.yml
- group: auth
  href: https://artifacts.apis.io/precleared-dev/security/precleared-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/precleared-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://precleared.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://precleared.dev/docs
- group: docs
  title: ''
  type: APIReference
  url: https://precleared.dev/api/v1/public-key
- group: commercial
  title: ''
  type: Pricing
  url: https://precleared.dev/buy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://precleared.dev/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://precleared.dev/privacy
created: '2026-11-21'
description: Precleared provides AI‑driven compliance checks for outbound cold‑email campaigns. It evaluates whether a given recipient address is allowed to be contacted under the applicable legal rules across multiple jurisdictions, returning a verdict, the rule citation, required email footer text, and a signed receipt. The service offers a free tier with limited daily checks and paid plans for higher volumes, and publishes public documentation, pricing, terms, and privacy policies on its website.
image: https://pub-bb2e103a32db4e198524a2e9ed8f35b4.r2.dev/lovp_431m5ren838qh8p2x76zjtfxxg/a1340268045e104b2ed2254796df61c7_1795222317220.png
json_schemas:
- name: CheckRequest
  property_count: 13
  slug: precleared-dev-check-request
- name: CheckResponse
  property_count: 15
  slug: precleared-dev-check-response
jsonld:
- class_count: 6
  name: Precleared Dev Context
  property_count: 52
  slug: precleared-dev-context
layout: provider
modified: '2026-11-21'
name: Precleared
nav: Providers
network: true
overview: 'Precleared publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 12 APIs, including Agent API, Check API, Checkout API, and 9 more. Tagged areas include Artificial Intelligence, Compliance, Email, Marketing, and Legal.


  The Precleared catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Precleared''s developer surface includes support, authentication, documentation, API reference, pricing, and 19 more developer resources.'
plans:
- name: Precleared Plans Pricing
  plan_count: 4
  slug: precleared-dev-plans-pricing
random_paper: 11
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: Precleared API Rules
  rule_count: 39
  severity_counts:
    error: 37
    hint: 0
    info: 1
    warn: 1
  slug: precleared-dev-rules
score:
  band: developing
  composite: 45.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.28
      facet: regulatory
      mean: 15.1
      score: 23.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 45.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.9
  coverage:
    artifact_dirs: 22
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 68.1
    developer_ergonomics: 29.1
    discoverability: 83.9
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 45.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 12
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
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Precleared Authentication
  slug: precleared-dev-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Precleared Domain Security
  slug: precleared-dev-domain-security
  summary_line: TLSv1.3 · HSTS
slug: precleared-dev
tags:
- Artificial Intelligence
- Compliance
- Email
- Marketing
- Legal
website: https://precleared.dev/
---
