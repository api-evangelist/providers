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
  band: agent-native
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
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 41.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 9
  human_in_the_loop: 1
  name: SellRaze Agentic Access
  operation_count: 18
  slug: sellraze-agentic-access
  summary_line: 18 operations · 9 acting · 1 human-in-the-loop
api_count: 2
apis:
- baseURL: https://api.platform.sellraze.com
  baseurl_source: declared
  description: The Account API from SellRaze, for account.
  name: SellRaze Account API
  slug: sellraze-account-api
- baseURL: https://api.platform.sellraze.com
  baseurl_source: declared
  description: The Analysis API from SellRaze, for analysis.
  name: SellRaze Analysis API
  slug: sellraze-analysis-api
- baseURL: https://api.platform.sellraze.com
  baseurl_source: declared
  description: The API keys API from SellRaze, for api keys.
  name: SellRaze API keys API
  slug: sellraze-api-keys-api
- baseURL: https://api.platform.sellraze.com
  baseurl_source: declared
  description: The Billing API from SellRaze, for billing.
  name: SellRaze Billing API
  slug: sellraze-billing-api
- baseURL: https://api.platform.sellraze.com
  baseurl_source: declared
  description: The Credits API from SellRaze, for credits.
  name: SellRaze Credits API
  slug: sellraze-credits-api
- baseURL: https://api.platform.sellraze.com
  baseurl_source: declared
  description: The Platform API from SellRaze, for platform.
  name: SellRaze Platform API
  slug: sellraze-platform-api
- baseURL: https://api.platform.sellraze.com
  baseurl_source: declared
  description: The Usage API from SellRaze, for usage.
  name: SellRaze Usage API
  slug: sellraze-usage-api
artifact_total: 23
common:
- group: agent
  href: https://artifacts.apis.io/sellraze/agentic-access/sellraze-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/sellraze-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/sellraze/rate-limits/sellraze-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/sellraze-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/sellraze/plans/sellraze-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sellraze-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/sellraze/rules/sellraze-rules.yml
  title: ''
  type: Spectral
  url: rules/sellraze-rules.yml
- group: design
  href: https://artifacts.apis.io/sellraze/json-ld/sellraze-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/sellraze-context.jsonld
- group: design
  href: https://artifacts.apis.io/sellraze/vocabulary/sellraze-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/sellraze-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/sellraze/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/sellraze/data-model/sellraze-data-model.yml
  title: ''
  type: DataModel
  url: data-model/sellraze-data-model.yml
- group: operate
  href: https://artifacts.apis.io/sellraze/changelog/sellraze-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/sellraze-changelog.yml
- group: design
  href: https://artifacts.apis.io/sellraze/conventions/sellraze-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/sellraze-conventions.yml
- group: design
  href: https://artifacts.apis.io/sellraze/conventions/sellraze-conventions.yml
  title: ''
  type: Conventions
  url: conventions/sellraze-conventions.yml
- group: design
  href: https://artifacts.apis.io/sellraze/lifecycle/sellraze-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/sellraze-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/sellraze/errors/sellraze-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/sellraze-problem-types.yml
- group: design
  href: https://artifacts.apis.io/sellraze/conformance/sellraze-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sellraze-conformance.yml
- group: other
  href: https://artifacts.apis.io/sellraze/overlays/sellraze-platform-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/sellraze-platform-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/sellraze/llms/sellraze-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sellraze-llms.txt
- group: other
  href: https://artifacts.apis.io/sellraze/hosts/sellraze-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/sellraze-hosts.yml
- group: build
  href: https://artifacts.apis.io/sellraze/integrations/sellraze-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/sellraze-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/sellraze/vendors/sellraze-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/sellraze-vendors.yml
- group: build
  href: https://artifacts.apis.io/sellraze/packages/sellraze-packages.yml
  title: ''
  type: SDKs
  url: packages/sellraze-packages.yml
- group: build
  href: https://artifacts.apis.io/sellraze/packages/sellraze-packages.yml
  title: ''
  type: Packages
  url: packages/sellraze-packages.yml
- group: auth
  href: https://artifacts.apis.io/sellraze/authentication/sellraze-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sellraze-authentication.yml
- group: auth
  href: https://artifacts.apis.io/sellraze/security/sellraze-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sellraze-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sellraze.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://platform.sellraze.com
- group: docs
  title: ''
  type: Documentation
  url: https://platform.sellraze.com/docs
- group: company
  title: ''
  type: Blog
  url: https://www.sellraze.com/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.sellraze.com/changelog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.sellraze.com/pricing
- group: start
  title: ''
  type: Login
  url: https://www.sellraze.com/auth/login
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sellraze.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.sellraze.com/tos
- group: operate
  title: ''
  type: StatusPage
  url: https://www.sellraze.com/status
- group: operate
  title: ''
  type: Support
  url: mailto:platform-support@sellraze.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/SellRaze
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/sellraze
- group: other
  title: ''
  type: X
  url: https://www.x.com/sellraze
- group: operate
  title: ''
  type: Discord
  url: https://discord.gg/hKbvHAHvvU
- group: other
  title: ''
  type: Playground
  url: https://platform.sellraze.com/playground
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.sellraze.com/privacy
created: '2026-12-23'
description: 'SellRaze is a reselling and cross-listing app (iOS, Android, desktop and web) that turns item photos into marketplace listings, generates titles and descriptions, suggests resale prices, cross-lists and auto-delists across eBay, Poshmark, Mercari, Depop, Vinted and Facebook Marketplace, and manages inventory and shipping. Its developer offering, SellRaze Platform, is a credit-billed product intelligence API: send photos of one item to POST /v1/analyze and get the product identity, condition, visible defects and a suggested listing price backed by eBay sold comparables.'
image: https://www.sellraze.com/assets/sellraze_embed.png
json_schemas:
- name: AccountResponse
  property_count: 6
  slug: sellraze-account-response
- name: BillingState
  property_count: 5
  slug: sellraze-billing-state
- name: CreatedAPIKeyResponse
  property_count: 10
  slug: sellraze-created-apikey-response
- name: CreditBalanceResponse
  property_count: 4
  slug: sellraze-credit-balance-response
- name: PurchaseResponse
  property_count: 8
  slug: sellraze-purchase-response
- name: UsageResponse
  property_count: 10
  slug: sellraze-usage-response
jsonld:
- class_count: 36
  name: Sellraze Context
  property_count: 94
  slug: sellraze-context
layout: provider
modified: '2026-12-23'
name: SellRaze
nav: Providers
network: true
overview: 'SellRaze publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Account API, Analysis API, API keys API, and 4 more. Tagged areas include Company, Reselling, E-Commerce, Marketplace, and Crosslisting.


  The SellRaze catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  SellRaze''s developer surface includes changelog, authentication, documentation, engineering blog, pricing, support, and 34 more developer resources.'
plans:
- name: SellRaze Plans Pricing
  plan_count: 4
  slug: sellraze-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 8
  name: SellRaze Rate Limits
  slug: sellraze-rate-limits
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: SellRaze API Rules
  rule_count: 52
  severity_counts:
    error: 45
    hint: 0
    info: 2
    warn: 5
  slug: sellraze-rules
score:
  band: strong
  composite: 64.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.02
      facet: regulatory
      mean: 15.1
      score: 21.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 63.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 63.99
  coverage:
    artifact_dirs: 27
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 76.1
    developer_ergonomics: 71.5
    discoverability: 73.2
    operational_transparency: 61.9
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
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: SellRaze Authentication
  slug: sellraze-authentication
  summary_line: http · 2 schemes
- kind: domain-security
  name: SellRaze Domain Security
  slug: sellraze-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 3
skills:
- name: sellraze-analyze-item
  slug: sellraze-analyze-item
  url: https://artifacts.apis.io/sellraze/skills/sellraze-analyze-item.md
- name: sellraze-billing-purchase-credits
  slug: sellraze-billing-purchase-credits
  url: https://artifacts.apis.io/sellraze/skills/sellraze-billing-purchase-credits.md
- name: sellraze-create-and-list-api-keys
  slug: sellraze-create-and-list-api-keys
  url: https://artifacts.apis.io/sellraze/skills/sellraze-create-and-list-api-keys.md
slug: sellraze
tags:
- Company
- Reselling
- E-Commerce
- Marketplace
- Crosslisting
- Product Recognition
- Pricing
- Computer Vision
- Artificial Intelligence
website: https://sellraze.com
---
