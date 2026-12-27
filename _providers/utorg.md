---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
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
    error_semantics: false
    event_surface_described: false
    idempotency: false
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
  score: 19.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://app.utpay.io
  baseurl_source: declared
  description: 'REST merchant API for the UTORG crypto purchase (fiat-to-crypto on-ramp) service: partners initialise and search orders, list orders, set postback, success and fail URLs, list currencies and convert b'
  name: UTORG Merchant API
  slug: merchant-api
artifact_total: 15
common:
- group: design
  href: https://artifacts.apis.io/utorg/rules/utorg-rules.yml
  title: ''
  type: Spectral
  url: rules/utorg-rules.yml
- group: design
  href: https://artifacts.apis.io/utorg/json-ld/utorg-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/utorg-context.jsonld
- group: design
  href: https://artifacts.apis.io/utorg/vocabulary/utorg-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/utorg-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/utorg/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/utorg/data-model/utorg-data-model.yml
  title: ''
  type: DataModel
  url: data-model/utorg-data-model.yml
- group: design
  href: https://artifacts.apis.io/utorg/components/utorg-components.yml
  title: ''
  type: Components
  url: components/utorg-components.yml
- group: design
  href: https://artifacts.apis.io/utorg/conventions/utorg-conventions.yml
  title: ''
  type: Conventions
  url: conventions/utorg-conventions.yml
- group: start
  href: https://artifacts.apis.io/utorg/sandbox/utorg-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/utorg-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/utorg/authentication/utorg-authentication.yml
  title: ''
  type: Authentication
  url: authentication/utorg-authentication.yml
- group: operate
  href: https://artifacts.apis.io/utorg/lifecycle/utorg-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/utorg-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/utorg/lifecycle/utorg-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/utorg-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/utorg/conformance/utorg-conformance.yml
  title: ''
  type: Conformance
  url: conformance/utorg-conformance.yml
- group: other
  href: https://artifacts.apis.io/utorg/overlays/utorg-merchant-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/utorg-merchant-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/utorg/llms/utorg-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/utorg-llms.txt
- group: auth
  href: https://artifacts.apis.io/utorg/well-known/utorg-support-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/utorg-support-security.txt
- group: agent
  href: https://artifacts.apis.io/utorg/well-known/utorg-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/utorg-well-known.yml
- group: other
  href: https://artifacts.apis.io/utorg/hosts/utorg-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/utorg-hosts.yml
- group: other
  href: https://artifacts.apis.io/utorg/vendors/utorg-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/utorg-vendors.yml
- group: build
  href: https://artifacts.apis.io/utorg/packages/utorg-packages.yml
  title: ''
  type: SDKs
  url: packages/utorg-packages.yml
- group: build
  href: https://artifacts.apis.io/utorg/packages/utorg-packages.yml
  title: ''
  type: Packages
  url: packages/utorg-packages.yml
- group: company
  title: ''
  type: Newsroom
  url: https://utorg.com/blog-categories/news
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/utorg
- group: auth
  href: https://artifacts.apis.io/utorg/security/utorg-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/utorg-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://utorg.com/
- group: company
  title: ''
  type: About
  url: https://utorg.com/about-utorg
- group: company
  title: ''
  type: Blog
  url: https://utorg.com/blog
- group: operate
  title: ''
  type: Support
  url: https://support.utorg.com/en/
- group: operate
  title: ''
  type: ContactSales
  url: https://utorg.com/contact-sales
- group: company
  title: ''
  type: Careers
  url: https://utorg.com/careers
- group: commercial
  title: ''
  type: TermsOfService
  url: https://utorg.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://utorg.com/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/utorg/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/utorgcom
created: '2026-12-24'
description: 'Utorg (UTORG Labs Holding Ltd) is a fintech company founded in 2020 and headquartered in Abu Dhabi, UAE, building MiCA-compliant digital asset infrastructure for consumers and businesses: an embedded crypto on-ramp and off-ramp widget, wallet infrastructure, global stablecoin settlements and stablecoin cards for fintechs, exchanges and dApps, alongside its consumer Utorg Hyper App self-custody wallet and crypto card. Its public site lists no developer documentation; integration is arranged through its sales team.'
image: https://cdn.prod.website-files.com/65cf47fc58d69927bf7027b2/69e6681be968d46449a07c44_Open%20Graf-b2.jpg
json_schemas:
- name: PostApiMerchantV1OrderFindResponse
  property_count: 5
  slug: utorg-post-api-merchant-v1-order-find-response
- name: PostApiMerchantV1OrderInitRequest
  property_count: 12
  slug: utorg-post-api-merchant-v1-order-init-request
- name: PostApiMerchantV1OrderInitResponse
  property_count: 3
  slug: utorg-post-api-merchant-v1-order-init-response
- name: PostApiMerchantV1OrderListRequest
  property_count: 3
  slug: utorg-post-api-merchant-v1-order-list-request
- name: PostApiMerchantV1OrderListResponse
  property_count: 5
  slug: utorg-post-api-merchant-v1-order-list-response
- name: PostApiMerchantV1SettingsCurrencyResponse
  property_count: 3
  slug: utorg-post-api-merchant-v1-settings-currency-response
jsonld:
- class_count: 16
  name: Utorg Context
  property_count: 27
  slug: utorg-context
layout: provider
modified: '2026-12-24'
name: UTORG
nav: Providers
network: true
overview: 'UTORG is listed with 1 API on the [APIs.io](https://apis.io/) network: Merchant API. Tagged areas include Company, Cryptocurrency, Fintech, Payments, and Stablecoins.


  The UTORG catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  UTORG''s developer surface includes sandbox, authentication, engineering blog, support, and 29 more developer resources.'
plans:
- name: UTORG Plans Pricing
  plan_count: 0
  slug: utorg-plans-pricing
random_paper: 1
rate_limits:
- limit_count: 0
  name: UTORG Rate Limits
  slug: utorg-rate-limits
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: UTORG API Rules
  rule_count: 42
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 1
  slug: utorg-rules
score:
  band: thin
  composite: 34.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.7
      facet: regulatory
      mean: 19.5
      score: 24.2
      weight: 0.15
    base: 33.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.04
  coverage:
    artifact_dirs: 27
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 43.6
    discoverability: 85.7
    operational_transparency: 21.4
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: derived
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
    score: 24.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: UTORG Authentication
  slug: utorg-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: UTORG Domain Security
  slug: utorg-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: utorg-configure-merchant-callbacks
  slug: utorg-configure-merchant-callbacks
  url: https://artifacts.apis.io/utorg/skills/utorg-configure-merchant-callbacks.md
- name: utorg-create-onramp-order
  slug: utorg-create-onramp-order
  url: https://artifacts.apis.io/utorg/skills/utorg-create-onramp-order.md
slug: utorg
tags:
- Company
- Cryptocurrency
- Fintech
- Payments
- Stablecoins
- Crypto On-Ramp
- Wallets
website: https://utorg.com/
---
