---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Enterprise · Self-serve signup
  onboarding: self-serve
  pricing: enterprise
  public: false
  source:
  - authentication
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 23.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://partner.upgrade.com/api/flexpay
  baseurl_source: declared
  description: REST API for the pay-monthly travel financing product UpLift built, now run by its acquirer Upgrade as Flex Pay. Partners use it to get marketing offers, create, read and confirm checkout orders and r
  name: UpLift Flex Pay API
  slug: uplift-flex-pay-api
artifact_total: 16
common:
- group: design
  href: https://artifacts.apis.io/uplift/rules/uplift-rules.yml
  title: ''
  type: Spectral
  url: rules/uplift-rules.yml
- group: design
  href: https://artifacts.apis.io/uplift/json-ld/uplift-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/uplift-context.jsonld
- group: design
  href: https://artifacts.apis.io/uplift/vocabulary/uplift-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/uplift-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/uplift/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/uplift/data-model/uplift-data-model.yml
  title: ''
  type: DataModel
  url: data-model/uplift-data-model.yml
- group: design
  href: https://artifacts.apis.io/uplift/components/uplift-components.yml
  title: ''
  type: Components
  url: components/uplift-components.yml
- group: design
  href: https://artifacts.apis.io/uplift/conventions/uplift-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/uplift-conventions.yml
- group: design
  href: https://artifacts.apis.io/uplift/conventions/uplift-conventions.yml
  title: ''
  type: Conventions
  url: conventions/uplift-conventions.yml
- group: start
  href: https://artifacts.apis.io/uplift/sandbox/uplift-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/uplift-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/uplift/authentication/uplift-authentication.yml
  title: ''
  type: Authentication
  url: authentication/uplift-authentication.yml
- group: design
  href: https://artifacts.apis.io/uplift/lifecycle/uplift-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/uplift-lifecycle.yml
- group: build
  href: https://artifacts.apis.io/uplift/errors/uplift-decline-codes.yml
  title: ''
  type: DeclineCodes
  url: errors/uplift-decline-codes.yml
- group: design
  href: https://artifacts.apis.io/uplift/errors/uplift-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/uplift-error-codes.yml
- group: design
  href: https://artifacts.apis.io/uplift/errors/uplift-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/uplift-problem-types.yml
- group: design
  href: https://artifacts.apis.io/uplift/conformance/uplift-conformance.yml
  title: ''
  type: Conformance
  url: conformance/uplift-conformance.yml
- group: other
  href: https://artifacts.apis.io/uplift/overlays/uplift-openapi-generated-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/uplift-openapi-generated-overlay.yaml
- group: other
  href: https://artifacts.apis.io/uplift/hosts/uplift-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/uplift-hosts.yml
- group: build
  href: https://artifacts.apis.io/uplift/integrations/uplift-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/uplift-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/uplift/vendors/uplift-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/uplift-vendors.yml
- group: build
  href: https://artifacts.apis.io/uplift/packages/uplift-packages.yml
  title: ''
  type: SDKs
  url: packages/uplift-packages.yml
- group: build
  href: https://artifacts.apis.io/uplift/packages/uplift-packages.yml
  title: ''
  type: Packages
  url: packages/uplift-packages.yml
- group: auth
  href: https://artifacts.apis.io/uplift/security/uplift-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/uplift-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://forgeglobal.com/uplift_stock/
created: '2026-12-24'
description: UpLift is a US fintech that offered buy now, pay later financing for travel purchases, sold through airlines, cruise lines and hotel chains in the US and Canada. Forge Global's listing says UpLift is no longer a private company, and the fintech lender Upgrade announced it was acquiring UpLift in July 2023. Its former domain, uplift.com, now redirects to Upgrade's Flex Pay product page. This record came from a harvest of secondary-market listings, and no developer surface of UpLift's own has been confirmed.
json_schemas:
- name: GetV1OrdersOrderidCardResponse
  property_count: 26
  slug: uplift-get-v1-orders-orderid-card-response
- name: GetV1TransactionsTransactionidResponse
  property_count: 12
  slug: uplift-get-v1-transactions-transactionid-response
- name: PostV1OrdersRequest
  property_count: 15
  slug: uplift-post-v1-orders-request
- name: PostV1TransactionsResponse
  property_count: 12
  slug: uplift-post-v1-transactions-response
- name: PostV1TransactionsTransactionidCaptureResponse
  property_count: 12
  slug: uplift-post-v1-transactions-transactionid-capture-response
- name: PostV1TransactionsTransactionidRefundResponse
  property_count: 12
  slug: uplift-post-v1-transactions-transactionid-refund-response
jsonld:
- class_count: 19
  name: Uplift Context
  property_count: 58
  slug: uplift-context
layout: provider
modified: '2026-12-24'
name: UpLift
nav: Providers
network: true
overview: 'UpLift is listed with 1 API on the [APIs.io](https://apis.io/) network: Flex Pay API. Tagged areas include Company, Fintech, Buy Now Pay Later, Travel, and Payments.


  The UpLift catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  UpLift''s developer surface includes sandbox, authentication, and 21 more developer resources.'
plans:
- name: UpLift Plans Pricing
  plan_count: 0
  slug: uplift-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 0
  name: UpLift Rate Limits
  slug: uplift-rate-limits
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: UpLift API Rules
  rule_count: 39
  severity_counts:
    error: 37
    hint: 0
    info: 1
    warn: 1
  slug: uplift-rules
score:
  band: emerging
  composite: 24.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 19.5
      score: 10.3
      weight: 0.15
    base: 26.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.76
  coverage:
    artifact_dirs: 25
    catalog_earned: 60.8
    catalog_earned_first_party: 0.0
    catalog_gap: 54.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 35.6
    contract_quality: 27.6
    developer_ergonomics: 43.6
    discoverability: 62.5
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
    - owner: catalog
      reason: venue_as_website
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 10.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: UpLift Authentication
  slug: uplift-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: UpLift Domain Security
  slug: uplift-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 3
skills:
- name: uplift-create-and-confirm-order
  slug: uplift-create-and-confirm-order
  url: https://artifacts.apis.io/uplift/skills/uplift-create-and-confirm-order.md
- name: uplift-flex-pay-checkout
  slug: uplift-flex-pay-checkout
  url: https://artifacts.apis.io/uplift/skills/uplift-flex-pay-checkout.md
- name: uplift-transaction-lifecycle
  slug: uplift-transaction-lifecycle
  url: https://artifacts.apis.io/uplift/skills/uplift-transaction-lifecycle.md
slug: uplift
tags:
- Company
- Fintech
- Buy Now Pay Later
- Travel
- Payments
- Consumer Lending
website: https://forgeglobal.com/uplift_stock/
---
