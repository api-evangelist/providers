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
    agent_skills: documented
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 45.7
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Magistry AI operating system REST API referenced from the developer portal.
  name: Magistry API
  slug: magistry-api
- description: 'Magistry API as documented publicly: 75 operations. Contract generated from the documentation by API Evangelist (2026-11-17); not the provider''s own document.'
  name: Magistry API
  slug: magistry-io-api
artifact_total: 17
asyncapis:
- description: ''
  name: Magistry Io Webhooks
  slug: magistry-io-webhooks
common:
- group: other
  href: https://artifacts.apis.io/magistry-io/capabilities/magistry-io-capability-edges.yml
  title: Magistry Business Capability Map
  type: CapabilityMap
  url: capabilities/magistry-io-capability-edges.yml
- group: operate
  href: https://artifacts.apis.io/magistry-io/rate-limits/magistry-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/magistry-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/magistry-io/plans/magistry-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/magistry-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/magistry-io/rules/magistry-io-rules.yml
  title: ''
  type: Spectral
  url: rules/magistry-io-rules.yml
- group: design
  href: https://artifacts.apis.io/magistry-io/json-ld/magistry-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/magistry-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/magistry-io/vocabulary/magistry-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/magistry-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/magistry-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/magistry-io/asyncapi/magistry-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/magistry-io-webhooks.yml
- group: design
  href: https://artifacts.apis.io/magistry-io/data-model/magistry-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/magistry-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/magistry-io/conventions/magistry-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/magistry-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/magistry-io/conventions/magistry-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/magistry-io-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.magistry.io/company/trust
- group: auth
  title: ''
  type: Security
  url: https://www.magistry.io/company/trust#disclosure
- group: auth
  href: https://artifacts.apis.io/magistry-io/authentication/magistry-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/magistry-io-authentication.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://www.magistry.io/platform/developers/versioning
- group: design
  href: https://artifacts.apis.io/magistry-io/lifecycle/magistry-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/magistry-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/magistry-io/conformance/magistry-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/magistry-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/magistry-io/llms/magistry-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/magistry-io-llms.txt
- group: auth
  href: https://artifacts.apis.io/magistry-io/well-known/magistry-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/magistry-io-security.txt
- group: auth
  href: https://artifacts.apis.io/magistry-io/well-known/magistry-io-magistry-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/magistry-io-magistry-security.txt
- group: agent
  href: https://artifacts.apis.io/magistry-io/well-known/magistry-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/magistry-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/magistry-io/hosts/magistry-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/magistry-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/magistry-io/vendors/magistry-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/magistry-io-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://www.magistry.io/support/help
- group: company
  title: ''
  type: Newsroom
  url: https://www.magistry.io/company/press
- group: start
  title: ''
  type: Login
  url: https://app.magistry.io/login
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.magistry.io/platform/developers
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.magistry.io/learn/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://www.magistry.io/support/docs
- group: auth
  href: https://artifacts.apis.io/magistry-io/security/magistry-io-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/magistry-io-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/magistry-io/security/magistry-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/magistry-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/magistry-io/security/magistry-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/magistry-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://magistry.io/
- group: docs
  title: ''
  type: APIReference
  url: https://www.magistry.io/api
- group: commercial
  title: ''
  type: Pricing
  url: https://www.magistry.io/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.magistry.io/learn/blog
- group: operate
  title: ''
  type: Roadmap
  url: https://www.magistry.io/learn/roadmap
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.magistry.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.magistry.io/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://www.magistry.io/status
coverage:
  checked: '2026-11-17'
  detail: Developer docs are served as a JavaScript‑rendered SPA, preventing machine‑readable spec discovery.
  evidence:
  - status: 200
    url: https://www.magistry.io/support/api
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-17'
description: Magistry builds an AI operating system for commerce, enabling autonomous management of online stores. Founded in The Hague, Netherlands, the platform offers AI agents that can modify product catalogs, pricing, ad campaigns, and more, with full audit trails and rollback capabilities. It integrates with major e‑commerce platforms like Shopify and supports a wide range of advertising networks. Magistry aims to make commerce automation as reliable as payroll systems, providing transparency, control, and scalability for merchants.
image: https://www.magistry.io/og?title=Magistry%20%E2%80%94%20The%20AI%20Operating%20System%20for%20Commerce&desc=Magistry%27s%20agents%20change%20your%20store%20and%20ad%20accounts%2C%20one%20owner%20per%20change%2C%20and%20a%20price%2C%20status%20or%20copy%20change%20they%20make%20can%20be%20undone%20from%20i
json_schemas:
- name: GetApiV1AuditResponse
  property_count: 1
  slug: magistry-io-get-api-v1-audit-response
- name: GetApiV1FinanceAccountsResponse
  property_count: 2
  slug: magistry-io-get-api-v1-finance-accounts-response
- name: GetApiV1FinanceBankAccountsResponse
  property_count: 2
  slug: magistry-io-get-api-v1-finance-bank-accounts-response
- name: PostApiV1FinanceExportsRequest
  property_count: 12
  slug: magistry-io-post-api-v1-finance-exports-request
- name: PostApiV1ReceiptsRequest
  property_count: 10
  slug: magistry-io-post-api-v1-receipts-request
- name: PostApiV1ReceiptsResponse
  property_count: 2
  slug: magistry-io-post-api-v1-receipts-response
jsonld:
- class_count: 11
  name: Magistry Io Context
  property_count: 23
  slug: magistry-io-context
layout: provider
modified: '2026-11-17'
name: Magistry
nav: Providers
network: true
overview: 'Magistry is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Commerce, Automation, E-Commerce, and Netherlands.


  The Magistry catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Magistry''s developer surface includes authentication, support, changelog, getting-started guide, API reference, pricing, engineering blog, and 33 more developer resources.'
plans:
- name: Magistry Plans Pricing
  plan_count: 4
  slug: magistry-io-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 4
  name: Magistry Rate Limits
  slug: magistry-io-rate-limits
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: Magistry API Rules
  rule_count: 47
  severity_counts:
    error: 39
    hint: 0
    info: 2
    warn: 6
  slug: magistry-io-rules
score:
  band: strong
  composite: 58.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.85
      facet: regulatory
      mean: 15.1
      score: 34.1
      weight: 0.15
    base: 55.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.7
  coverage:
    artifact_dirs: 28
    catalog_earned: 81.8
    catalog_earned_first_party: 24.0
    catalog_gap: 33.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 22.0
    contract_quality: 35.7
    developer_ergonomics: 52.8
    discoverability: 76.8
    operational_transparency: 85.7
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - netherlands
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - benelux
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 58.7
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/magistry-io/magistry-io-2026-12-08T225741.png
security:
- kind: authentication
  name: Magistry Authentication
  slug: magistry-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Magistry Domain Security
  slug: magistry-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Magistry Vulnerability Disclosure
  slug: magistry-io-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: Magistry Trust Center
  slug: magistry-io-trust-center
  summary_line: SOC 2, ISO 27001, PCI DSS, GDPR
slug: magistry-io
tags:
- Artificial Intelligence
- Commerce
- Automation
- E-Commerce
- Netherlands
website: https://magistry.io/
---
