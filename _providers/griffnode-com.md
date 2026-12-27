---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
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
    error_semantics: derived
    event_surface_described: verified
    idempotency: derived
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: most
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
  score: 37.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: GriffNode Public Merchant API
  name: GriffNode API
  slug: griffnode-api
- baseURL: https://api.griffnode.com/v1
  baseurl_source: declared
  description: 'Accept Bitcoin, Litecoin, Dogecoin, Dash, Ethereum and ERC-20 tokens. Server-to-server, authenticated with a secret API key (`Authorization: Bearer sk_live_…` for live, or `sk_test_…` for test mode — '
  name: GriffNode API API
  slug: griffnode-api-api
artifact_total: 15
asyncapis:
- description: ''
  name: Griffnode Com Webhooks
  slug: griffnode-com-webhooks
common:
- group: design
  href: https://artifacts.apis.io/griffnode-com/rules/griffnode-com-rules.yml
  title: ''
  type: Spectral
  url: rules/griffnode-com-rules.yml
- group: design
  href: https://artifacts.apis.io/griffnode-com/json-ld/griffnode-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/griffnode-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/griffnode-com/vocabulary/griffnode-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/griffnode-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/griffnode-com/conventions/griffnode-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/griffnode-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/griffnode-com/conventions/griffnode-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/griffnode-com-conventions.yml
- group: operate
  href: https://artifacts.apis.io/griffnode-com/rate-limits/griffnode-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/griffnode-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/griffnode-com/plans/griffnode-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/griffnode-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/griffnode-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/griffnode-com/asyncapi/griffnode-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/griffnode-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/griffnode-com/data-model/griffnode-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/griffnode-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/griffnode-com/authentication/griffnode-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/griffnode-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/griffnode-com/errors/griffnode-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/griffnode-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/griffnode-com/conformance/griffnode-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/griffnode-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/griffnode-com/llms/griffnode-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/griffnode-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/griffnode-com/well-known/griffnode-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/griffnode-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/griffnode-com/hosts/griffnode-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/griffnode-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/griffnode-com/vendors/griffnode-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/griffnode-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/griffnode-com/packages/griffnode-com-packages.yml
  title: ''
  type: SDKs
  url: packages/griffnode-com-packages.yml
- group: build
  href: https://artifacts.apis.io/griffnode-com/packages/griffnode-com-packages.yml
  title: ''
  type: Packages
  url: packages/griffnode-com-packages.yml
- group: start
  title: ''
  type: Login
  url: https://griffnode.com/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/GriffNode
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.griffnode.com/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.griffnode.com/quick-start
- group: auth
  href: https://artifacts.apis.io/griffnode-com/security/griffnode-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/griffnode-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://griffnode.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.griffnode.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.griffnode.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://info.griffnode.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://info.griffnode.com/blog
- group: operate
  title: ''
  type: Support
  url: https://info.griffnode.com/faq
- group: operate
  title: ''
  type: StatusPage
  url: https://status.griffnode.com/
created: '2026-11-10'
description: GriffNode provides a non-custodial crypto payment gateway for merchants, enabling acceptance of Bitcoin, Ethereum, Litecoin, Dogecoin, Dash and major stablecoins directly to the merchant’s own wallet. The service emphasizes no chargebacks, instant settlement, and full control over funds, positioning itself as a secure, self‑custody payment solution for online and physical commerce.
image: https://static.griffnode.com/images/shared/logos/griffnode-og.png?v=07443e0
json_schemas:
- name: Account
  property_count: 3
  slug: griffnode-com-account
- name: CreateDetailedTransactionRequest
  property_count: 8
  slug: griffnode-com-create-detailed-transaction-request
- name: CreateTransactionRequest
  property_count: 7
  slug: griffnode-com-create-transaction-request
- name: Invoice
  property_count: 9
  slug: griffnode-com-invoice
- name: Plan
  property_count: 11
  slug: griffnode-com-plan
- name: Transaction
  property_count: 27
  slug: griffnode-com-transaction
jsonld:
- class_count: 20
  name: Griffnode Com Context
  property_count: 75
  slug: griffnode-com-context
layout: provider
modified: '2026-11-10'
name: GriffNode
nav: Providers
network: true
overview: 'GriffNode publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including API API, and 1 more. Tagged areas include Cryptocurrency, Payments, Non-custodial, Merchants, and Gateways.


  The GriffNode catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  GriffNode''s developer surface includes authentication, changelog, getting-started guide, documentation, API reference, pricing, engineering blog, and 24 more developer resources.'
plans:
- name: GriffNode Plans Pricing
  plan_count: 4
  slug: griffnode-com-plans-pricing
random_paper: 32
rate_limits:
- limit_count: 1
  name: GriffNode Rate Limits
  slug: griffnode-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 101
  extends:
  - spectral:oas
  name: GriffNode API Rules
  rule_count: 60
  severity_counts:
    error: 55
    hint: 0
    info: 2
    warn: 3
  slug: griffnode-com-rules
score:
  band: developing
  composite: 54.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.07
      facet: regulatory
      mean: 19.5
      score: 12.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 55.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.13
  coverage:
    artifact_dirs: 28
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 35.6
    contract_quality: 62.7
    developer_ergonomics: 59.8
    discoverability: 73.2
    operational_transparency: 59.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 54.1
  provenance:
    conformance: first-party
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/griffnode-com/griffnode-com-2026-12-08T213327.png
security:
- kind: authentication
  name: GriffNode Authentication
  slug: griffnode-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: GriffNode Domain Security
  slug: griffnode-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: griffnode-com
tags:
- Cryptocurrency
- Payments
- Non-custodial
- Merchants
- Gateways
website: https://griffnode.com/
---
