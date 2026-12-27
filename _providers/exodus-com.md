---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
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
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 21
  human_in_the_loop: 0
  name: Exodus Agentic Access
  operation_count: 38
  slug: exodus-com-agentic-access
  summary_line: 38 operations · 21 acting
api_count: 1
apis:
- baseURL: https://checkout-api.exodus.com
  baseurl_source: declared
  description: The Checkouts API from Exodus — 4 operation(s) for checkouts.
  name: Exodus Checkouts API
  slug: exodus-com-checkouts-api
- baseURL: https://checkout-api.exodus.com
  baseurl_source: declared
  description: The Payments API from Exodus — 8 operation(s) for payments.
  name: Exodus Payments API
  slug: exodus-com-payments-api
- baseURL: https://checkout-api.exodus.com
  baseurl_source: declared
  description: The Reports API from Exodus — 3 operation(s) for reports.
  name: Exodus Reports API
  slug: exodus-com-reports-api
- baseURL: https://checkout-api.exodus.com
  baseurl_source: declared
  description: The Settings API from Exodus — 4 operation(s) for settings.
  name: Exodus Settings API
  slug: exodus-com-settings-api
- baseURL: https://checkout-api.exodus.com
  baseurl_source: declared
  description: The Subscription checkouts API from Exodus — 3 operation(s) for subscription checkouts.
  name: Exodus Subscription checkouts API
  slug: exodus-com-subscription-checkouts-api
- baseURL: https://checkout-api.exodus.com
  baseurl_source: declared
  description: The Subscriptions API from Exodus — 8 operation(s) for subscriptions.
  name: Exodus Subscriptions API
  slug: exodus-com-subscriptions-api
- baseURL: https://checkout-api.exodus.com
  baseurl_source: declared
  description: The Webhook events API from Exodus — 1 operation(s) for webhook events.
  name: Exodus Webhook events API
  slug: exodus-com-webhook-events-api
artifact_total: 20
common:
- group: other
  href: https://artifacts.apis.io/exodus-com/capabilities/exodus-com-capability-edges.yml
  title: Exodus Business Capability Map
  type: CapabilityMap
  url: capabilities/exodus-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/exodus-com/agentic-access/exodus-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/exodus-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/exodus-com/rules/exodus-com-rules.yml
  title: ''
  type: Spectral
  url: rules/exodus-com-rules.yml
- group: design
  href: https://artifacts.apis.io/exodus-com/json-ld/exodus-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/exodus-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/exodus-com/vocabulary/exodus-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/exodus-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/exodus-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/exodus-com/data-model/exodus-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/exodus-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/exodus-com/errors/exodus-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/exodus-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/exodus-com/conformance/exodus-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/exodus-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/exodus-com/llms/exodus-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/exodus-com-llms.txt
- group: other
  href: https://artifacts.apis.io/exodus-com/hosts/exodus-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/exodus-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/exodus-com/vendors/exodus-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/exodus-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.exodus.com/terms
- group: operate
  title: ''
  type: Support
  url: https://www.exodus.com/support
- group: auth
  title: ''
  type: Security
  url: https://www.exodus.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.exodus.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://docs.exodus.com/open-source/hydra/features/pricing
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/dcastagnoli
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.exodus.com/xoswap/resources/changelog
- group: docs
  title: ''
  type: APIReference
  url: https://docs.exodus.com/checkout/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.exodus.com/checkout/quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://docs.exodus.com/
- group: auth
  href: https://artifacts.apis.io/exodus-com/authentication/exodus-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/exodus-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/exodus-com/security/exodus-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/exodus-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://exodus.com/
created: '2026-11-16'
description: Exodus is a crypto wallet and financial services platform that enables users to send, receive, swap, and manage a wide range of digital assets. It offers mobile and desktop applications, hardware wallet integrations, staking rewards, and B2B self‑custody solutions. The company emphasizes security, user‑friendly design, and 24/7 support, serving both retail consumers and enterprise clients.
image: https://www.exodus.com/images/home/opengraph-image.jpg
json_schemas:
- name: Charge
  property_count: 21
  slug: exodus-com-charge
- name: Checkout
  property_count: 15
  slug: exodus-com-checkout
- name: Payment
  property_count: 16
  slug: exodus-com-payment
- name: Settings
  property_count: 15
  slug: exodus-com-settings
- name: SubscriptionCheckout
  property_count: 30
  slug: exodus-com-subscription-checkout
- name: SubscriptionDetail
  property_count: 25
  slug: exodus-com-subscription-detail
jsonld:
- class_count: 13
  name: Exodus Com Context
  property_count: 96
  slug: exodus-com-context
layout: provider
modified: '2026-11-16'
name: Exodus
nav: Providers
network: true
overview: 'Exodus publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Checkouts API, Payments API, Reports API, and 4 more. Tagged areas include Company, Cryptocurrency, Wallets, Finance, and Payments.


  The Exodus catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Exodus'' developer surface includes support, pricing, changelog, API reference, getting-started guide, documentation, authentication, and 18 more developer resources.'
random_paper: 28
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Exodus API Rules
  rule_count: 56
  severity_counts:
    error: 48
    hint: 0
    info: 2
    warn: 6
  slug: exodus-com-rules
score:
  band: developing
  composite: 45.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.02
      facet: regulatory
      mean: 19.5
      score: 26.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 45.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.65
  coverage:
    artifact_dirs: 20
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 22.0
    contract_quality: 69.5
    developer_ergonomics: 45.9
    discoverability: 73.2
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 45.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 26.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Exodus Authentication
  slug: exodus-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Exodus Domain Security
  slug: exodus-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 2
skills:
- name: exodus-com-create-and-retrieve-checkout
  slug: exodus-com-create-and-retrieve-checkout
  url: https://artifacts.apis.io/exodus-com/skills/exodus-com-create-and-retrieve-checkout.md
- name: exodus-com-manage-subscription
  slug: exodus-com-manage-subscription
  url: https://artifacts.apis.io/exodus-com/skills/exodus-com-manage-subscription.md
slug: exodus-com
tags:
- Company
- Cryptocurrency
- Wallets
- Finance
- Payments
- Security
website: https://exodus.com/
---
