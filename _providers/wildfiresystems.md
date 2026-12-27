---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - authentication
  - rate-limits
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
    idempotency: false
    markdown_negotiation: true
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
  score: 22.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.wfi.re
  baseurl_source: declared
  description: Wildfire REST APIs (merchants and domains, commissions and callbacks, devices, vanity URLs, gift-card redemption) on api.wfi.re, documented in Wildfire's knowledge base and published Postman collectio
  name: Wildfire Systems API
  slug: wildfiresystems-api
artifact_total: 10
common:
- group: operate
  href: https://artifacts.apis.io/wildfiresystems/rate-limits/wildfiresystems-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/wildfiresystems-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/wildfiresystems/rules/wildfiresystems-rules.yml
  title: ''
  type: Spectral
  url: rules/wildfiresystems-rules.yml
- group: design
  href: https://artifacts.apis.io/wildfiresystems/json-ld/wildfiresystems-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/wildfiresystems-context.jsonld
- group: design
  href: https://artifacts.apis.io/wildfiresystems/vocabulary/wildfiresystems-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/wildfiresystems-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/wildfiresystems/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/wildfiresystems/data-model/wildfiresystems-data-model.yml
  title: ''
  type: DataModel
  url: data-model/wildfiresystems-data-model.yml
- group: design
  href: https://artifacts.apis.io/wildfiresystems/conventions/wildfiresystems-conventions.yml
  title: ''
  type: Conventions
  url: conventions/wildfiresystems-conventions.yml
- group: start
  href: https://artifacts.apis.io/wildfiresystems/sandbox/wildfiresystems-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/wildfiresystems-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/wildfiresystems/authentication/wildfiresystems-authentication.yml
  title: ''
  type: Authentication
  url: authentication/wildfiresystems-authentication.yml
- group: design
  href: https://artifacts.apis.io/wildfiresystems/lifecycle/wildfiresystems-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/wildfiresystems-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/wildfiresystems/errors/wildfiresystems-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/wildfiresystems-problem-types.yml
- group: design
  href: https://artifacts.apis.io/wildfiresystems/conformance/wildfiresystems-conformance.yml
  title: ''
  type: Conformance
  url: conformance/wildfiresystems-conformance.yml
- group: other
  href: https://artifacts.apis.io/wildfiresystems/overlays/wildfiresystems-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/wildfiresystems-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/wildfiresystems/llms/wildfiresystems-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/wildfiresystems-llms.txt
- group: other
  href: https://artifacts.apis.io/wildfiresystems/hosts/wildfiresystems-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/wildfiresystems-hosts.yml
- group: other
  href: https://artifacts.apis.io/wildfiresystems/vendors/wildfiresystems-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/wildfiresystems-vendors.yml
- group: build
  href: https://artifacts.apis.io/wildfiresystems/packages/wildfiresystems-packages.yml
  title: ''
  type: SDKs
  url: packages/wildfiresystems-packages.yml
- group: build
  href: https://artifacts.apis.io/wildfiresystems/packages/wildfiresystems-packages.yml
  title: ''
  type: Packages
  url: packages/wildfiresystems-packages.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.wildfire-corp.com/news
- group: start
  title: ''
  type: GettingStarted
  url: https://kb.wildfire-corp.com/shopping-portal-onboarding-guide
- group: auth
  href: https://artifacts.apis.io/wildfiresystems/security/wildfiresystems-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wildfiresystems-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.wildfire-corp.com/
- group: docs
  title: ''
  type: Documentation
  url: https://kb.wildfire-corp.com/
- group: docs
  title: ''
  type: APIReference
  url: https://kb.wildfire-corp.com/api-overview
- group: build
  title: ''
  type: Postman
  url: https://documenter.getpostman.com/view/24961/RWgqVyV2
- group: agent
  title: ''
  type: LLMsTxt
  url: https://kb.wildfire-corp.com/llms.txt
- group: operate
  title: ''
  type: Support
  url: https://support.wildfire-corp.com/
- group: company
  title: ''
  type: Blog
  url: https://www.wildfire-corp.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.wildfire-corp.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://support.wildfire-corp.com/for-wildlink-users/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://support.wildfire-corp.com/for-wildlink-users/privacy-policy
- group: operate
  title: ''
  type: Contact
  url: https://www.wildfire-corp.com/contact-us
- group: other
  title: ''
  type: X-SecondaryMarket
  url: https://equityzen.com/company/wildfiresystems
created: '2026-12-25'
description: Wildfire Systems, Inc. (Wildfire) is a Solana Beach, California fintech that provides a white-label shopping rewards, cashback and loyalty platform for banks, fintechs, browser extensions and AI commerce companies. Partners use the Wildfire Commerce Network, merchant and coupon JSON data feeds, and REST APIs for merchants, commissions, callbacks and gift-card redemption to build offer walls, cashback browser extensions and shopping portals, and to monetize AI-generated product recommendations through RevenueEngine.
image: https://www.wildfire-corp.com/hubfs/Wildfire%20Systems%20logo/Wildfire%20Vertical%20White%20on%20Purple.jpg
json_schemas:
- name: GetV5PublicCommissionResponse
  property_count: 1
  slug: wildfiresystems-get-v5-public-commission-response
jsonld:
- class_count: 1
  name: Wildfiresystems Context
  property_count: 1
  slug: wildfiresystems-context
layout: provider
modified: '2026-12-25'
name: Wildfire Systems
nav: Providers
network: true
overview: 'Wildfire Systems publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Loyalty, Rewards, and Cashback.


  The Wildfire Systems catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Wildfire Systems'' developer surface includes sandbox, authentication, getting-started guide, documentation, API reference, support, engineering blog, and 26 more developer resources.'
plans:
- name: Wildfire Systems Plans Pricing
  plan_count: 0
  slug: wildfiresystems-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 1
  name: Wildfire Systems Rate Limits
  slug: wildfiresystems-rate-limits
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: Wildfire Systems API Rules
  rule_count: 42
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 1
  slug: wildfiresystems-rules
score:
  band: thin
  composite: 37.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    base: 36.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.26
  coverage:
    artifact_dirs: 26
    catalog_earned: 61.2
    catalog_earned_first_party: 8.0
    catalog_gap: 53.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 25.5
    contract_governance: 22.0
    contract_quality: 21.2
    developer_ergonomics: 66.9
    discoverability: 75.0
    operational_transparency: 19.0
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
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Wildfire Systems Authentication
  slug: wildfiresystems-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Wildfire Systems Domain Security
  slug: wildfiresystems-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: wildfiresystems-create-device
  slug: wildfiresystems-create-device
  url: https://artifacts.apis.io/wildfiresystems/skills/wildfiresystems-create-device.md
- name: wildfiresystems-review-commissions
  slug: wildfiresystems-review-commissions
  url: https://artifacts.apis.io/wildfiresystems/skills/wildfiresystems-review-commissions.md
slug: wildfiresystems
tags:
- Company
- Fintech
- Loyalty
- Rewards
- Cashback
- Affiliate Marketing
- Commerce
- Coupons
website: https://www.wildfire-corp.com/
---
