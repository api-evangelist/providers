---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: half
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
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 46.7
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API for PlatformDTC as documented in the API reference.
  name: PlatformDTC API
  slug: platformdtc-api
- baseURL: https://api.platformdtc.com
  baseurl_source: declared
  description: 'PlatformDTC API as documented publicly: 62 operations. Contract generated from the documentation by API Evangelist (2026-11-21); not the provider''s own document.'
  name: PlatformDTC API
  slug: platformdtc-com-api
artifact_total: 17
asyncapis:
- description: ''
  name: Platformdtc Com Webhooks
  slug: platformdtc-com-webhooks
common:
- group: other
  href: https://artifacts.apis.io/platformdtc-com/capabilities/platformdtc-com-capability-edges.yml
  title: PlatformDTC Business Capability Map
  type: CapabilityMap
  url: capabilities/platformdtc-com-capability-edges.yml
- group: operate
  href: https://artifacts.apis.io/platformdtc-com/rate-limits/platformdtc-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/platformdtc-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/platformdtc-com/plans/platformdtc-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/platformdtc-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/platformdtc-com/rules/platformdtc-com-rules.yml
  title: ''
  type: Spectral
  url: rules/platformdtc-com-rules.yml
- group: design
  href: https://artifacts.apis.io/platformdtc-com/json-ld/platformdtc-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/platformdtc-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/platformdtc-com/vocabulary/platformdtc-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/platformdtc-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/platformdtc-com/asyncapi/platformdtc-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/platformdtc-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/platformdtc-com/data-model/platformdtc-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/platformdtc-com-data-model.yml
- group: build
  href: https://artifacts.apis.io/platformdtc-com/cli/platformdtc-com-cli.yml
  title: ''
  type: CLI
  url: cli/platformdtc-com-cli.yml
- group: operate
  href: https://artifacts.apis.io/platformdtc-com/changelog/platformdtc-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/platformdtc-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/platformdtc-com/conventions/platformdtc-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/platformdtc-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/platformdtc-com/conventions/platformdtc-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/platformdtc-com-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://platformdtc.com/compliance
- group: auth
  href: https://artifacts.apis.io/platformdtc-com/authentication/platformdtc-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/platformdtc-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/platformdtc-com/conformance/platformdtc-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/platformdtc-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/platformdtc-com/llms/platformdtc-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/platformdtc-com-llms.txt
- group: other
  href: https://artifacts.apis.io/platformdtc-com/a2a/platformdtc-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/platformdtc-com-a2a.yml
- group: auth
  href: https://artifacts.apis.io/platformdtc-com/well-known/platformdtc-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/platformdtc-com-security.txt
- group: agent
  href: https://artifacts.apis.io/platformdtc-com/well-known/platformdtc-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/platformdtc-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/platformdtc-com/hosts/platformdtc-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/platformdtc-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/platformdtc-com/vendors/platformdtc-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/platformdtc-com-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.platformdtc.com
- group: start
  title: ''
  type: SignUp
  url: https://platformdtc.com/register
- group: auth
  title: ''
  type: Security
  url: https://platformdtc.com/security
- group: operate
  title: ''
  type: ChangeLog
  url: https://platformdtc.com/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.platformdtc.com/get-started/quickstart/
- group: auth
  href: https://artifacts.apis.io/platformdtc-com/security/platformdtc-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/platformdtc-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/platformdtc-com/security/platformdtc-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/platformdtc-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/platformdtc-com/security/platformdtc-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/platformdtc-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://platformdtc.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.platformdtc.com
- group: docs
  title: ''
  type: APIReference
  url: https://docs.platformdtc.com
- group: company
  title: ''
  type: Blog
  url: https://platformdtc.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://platformdtc.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://platformdtc.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://platformdtc.com/privacy-policy
coverage:
  checked: '2026-11-21'
  detail: API reference pages are HTML without a downloadable OpenAPI or other machine‑readable contract.
  evidence:
  - status: 200
    url: https://docs.platformdtc.com/api-reference/overview
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-21'
description: PlatformDTC is an AI‑powered commerce platform for direct‑to‑consumer brands. It offers storefront, checkout, subscriptions, payments, fulfilment, marketing and support, all unified and operable via audited APIs that agents can use. The service aims to simplify running ecommerce businesses with AI‑driven insights and automation, charging 2.9% + $0.30 per card sale with no plan fee.
image: https://platformdtc.com/assets/og/platformdtc.jpg
json_schemas:
- name: GetEventsResponse
  property_count: 4
  slug: platformdtc-com-get-events-response
- name: PatchHeartbeatTasksTaskidRequest
  property_count: 4
  slug: platformdtc-com-patch-heartbeat-tasks-taskid-request
- name: PostA2ARequest
  property_count: 4
  slug: platformdtc-com-post-a2-arequest
- name: PostHeartbeatTasksRequest
  property_count: 5
  slug: platformdtc-com-post-heartbeat-tasks-request
- name: PostHooksDtcRequest
  property_count: 3
  slug: platformdtc-com-post-hooks-dtc-request
- name: PostMcpRequest
  property_count: 4
  slug: platformdtc-com-post-mcp-request
jsonld:
- class_count: 11
  name: Platformdtc Com Context
  property_count: 19
  slug: platformdtc-com-context
layout: provider
modified: '2026-11-21'
name: PlatformDTC
nav: Providers
network: true
overview: 'PlatformDTC is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include E-Commerce, Artificial Intelligence, Payments, Subscription, and Checkout.


  The PlatformDTC catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  PlatformDTC''s developer surface includes CLI, changelog, authentication, signup flow, getting-started guide, documentation, API reference, and 29 more developer resources.'
plans:
- name: PlatformDTC Plans Pricing
  plan_count: 1
  slug: platformdtc-com-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 1
  name: PlatformDTC Rate Limits
  slug: platformdtc-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: PlatformDTC API Rules
  rule_count: 45
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 5
  slug: platformdtc-com-rules
score:
  band: developing
  composite: 52.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.78
      facet: regulatory
      mean: 19.5
      score: 31.4
      weight: 0.15
    base: 51.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.92
  coverage:
    artifact_dirs: 28
    catalog_earned: 73.8
    catalog_earned_first_party: 16.0
    catalog_gap: 41.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 22.0
    contract_quality: 36.8
    developer_ergonomics: 51.2
    discoverability: 75.0
    operational_transparency: 64.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 52.9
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
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 31.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: PlatformDTC Authentication
  slug: platformdtc-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: PlatformDTC Domain Security
  slug: platformdtc-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: PlatformDTC Vulnerability Disclosure
  slug: platformdtc-com-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: PlatformDTC Trust Center
  slug: platformdtc-com-trust-center
  summary_line: PCI DSS
slug: platformdtc-com
tags:
- E-Commerce
- Artificial Intelligence
- Payments
- Subscription
- Checkout
- Merchant Platform
- Direct to Consumer
website: https://platformdtc.com/
---
