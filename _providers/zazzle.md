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
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 47.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Zazzle Agentic Access
  operation_count: 3
  slug: zazzle-agentic-access
  summary_line: 3 operations
api_count: 3
apis:
- baseURL: https://www.zazzle.com/api/create/
  baseurl_source: declared
  description: Build a purchasable Zazzle product from a template plus partner-supplied images and text.
  name: Zazzle Create a Product API
  slug: zazzle-create-a-product-api
- baseURL: https://www.zazzle.com/api/create/
  baseurl_source: declared
  description: Dynamic product mockup image rendering.
  name: Zazzle Real View API
  slug: zazzle-realview-api
- baseURL: https://www.zazzle.com/api/create/
  baseurl_source: declared
  description: Maker order retrieval, acknowledgement, packing sheets and shipping labels.
  name: Zazzle Vendor API
  slug: zazzle-vendor-api
artifact_total: 13
collections:
- collection_type: open
  name: Zazzle Create-a-Product Create a Product API
  slug: open-zazzle-create-a-product-api
- collection_type: open
  name: Zazzle Product Image Real View API
  slug: open-zazzle-realview-api
- collection_type: open
  name: Zazzle (Maker) API v100 Vendor API
  slug: open-zazzle-vendor-api
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://www.zazzle.com/feed
- group: agent
  href: https://artifacts.apis.io/zazzle/mcp/zazzle-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/zazzle-mcp.yml
- group: other
  href: https://artifacts.apis.io/zazzle/overlays/zazzle-create-a-product-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/zazzle-create-a-product-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://www.zazzle.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.zazzle.com/api
- group: docs
  title: ''
  type: Documentation
  url: https://www.zazzle.com/sell/developers
- group: docs
  title: ''
  type: APIReference
  url: https://asset.zcache.com/assets/graphics/z4/uniquePages/zAPI/ZazzleApiGuide.v3.pdf
- group: start
  title: ''
  type: GettingStarted
  url: https://help.zazzle.com/hc/en-us/sections/360005063194-Create-A-Product-API
- group: operate
  title: ''
  type: Support
  url: https://www.zazzle.com/about/ask
- group: operate
  title: ''
  type: HelpCenter
  url: https://makerhelp.zazzle.com/hc/en-us
- group: operate
  title: ''
  type: Community
  url: https://community.zazzle.com/
- group: start
  title: ''
  type: SignUp
  url: https://www.zazzle.com/lgn/registration
- group: start
  title: ''
  type: Login
  url: https://www.zazzle.com/lgn/signin
- group: commercial
  title: ''
  type: Pricing
  url: https://www.zazzle.com/sell/affiliates
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.zazzle.com/terms/user_agreement
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.zazzle.com/terms/privacy_notice
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/zazzle
- group: auth
  title: ''
  type: Security
  url: https://www.zazzle.com/.well-known/security.txt
- group: auth
  href: https://artifacts.apis.io/zazzle/security/zazzle-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/zazzle-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/zazzle/security/zazzle-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zazzle-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/zazzle/well-known/zazzle-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/zazzle-well-known.yml
- group: auth
  href: https://artifacts.apis.io/zazzle/authentication/zazzle-authentication.yml
  title: ''
  type: Authentication
  url: authentication/zazzle-authentication.yml
- group: design
  href: https://artifacts.apis.io/zazzle/conventions/zazzle-conventions.yml
  title: ''
  type: Conventions
  url: conventions/zazzle-conventions.yml
- group: design
  href: https://artifacts.apis.io/zazzle/errors/zazzle-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/zazzle-problem-types.yml
- group: design
  href: https://artifacts.apis.io/zazzle/lifecycle/zazzle-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/zazzle-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/zazzle/conformance/zazzle-conformance.yml
  title: ''
  type: Conformance
  url: conformance/zazzle-conformance.yml
- group: design
  href: https://artifacts.apis.io/zazzle/data-model/zazzle-data-model.yml
  title: ''
  type: DataModel
  url: data-model/zazzle-data-model.yml
- group: build
  href: https://artifacts.apis.io/zazzle/packages/zazzle-packages.yml
  title: ''
  type: Packages
  url: packages/zazzle-packages.yml
- group: start
  href: https://artifacts.apis.io/zazzle/sandbox/zazzle-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/zazzle-sandbox.yml
- group: agent
  href: https://artifacts.apis.io/zazzle/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/zazzle/llms/zazzle-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/zazzle-llms.txt
- group: agent
  href: https://artifacts.apis.io/zazzle/agentic-access/zazzle-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/zazzle-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/zazzle/terms/zazzle-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/zazzle-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/zazzle/privacy/zazzle-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/zazzle-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/zazzle/eligibility/zazzle-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/zazzle-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/zazzle/ai-preferences/zazzle-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/zazzle-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/zazzle/data-license/zazzle-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/zazzle-data-license.yml
created: '2026-08-05'
description: 'Zazzle is an online marketplace and on-demand manufacturing platform where independent designers, brands and shoppers create and buy customized physical products — invitations, cards, apparel, mugs, signage, business products and hundreds of other made-to-order goods. Zazzle exposes three distinct public integration surfaces rather than one general-purpose REST API: the Create-a-Product API, a URL "linkover" contract that injects a partner site''s images and text into a Zazzle product template and returns a purchasable product (or a whole "Templates Buffet" of them); the RealView image service, which renders a dynamic product mockup of that same template for preview on the partner''s own page; and the partner-gated Vendor (Maker) API, an XML RPC endpoint that Zazzle manufacturing partners use to pull new orders, acknowledge them, fetch packing sheets and print files, and buy or void Zazzle-issued shipping labels. The Create-a-Product surface is monetized through the Zazzle
  Associates/Ambassador program, with partners setting their own royalty and earning a referral share on each sale.'
image: https://asset.zcache.com/assets/graphics/z5/global/zazzle_white.svg
layout: provider
modified: '2026-10-06'
name: Zazzle
nav: Providers
network: true
overview: 'Zazzle publishes 3 API contracts indexed on the [APIs.io](https://apis.io/) network: Create a Product API, Real View API, and Vendor API. Tagged areas include Company, E-Commerce, Marketplace, Print on Demand, and Manufacturing.


  The Zazzle catalog on APIs.io includes 1 Spectral governance ruleset.


  Zazzle''s developer surface includes documentation, API reference, getting-started guide, support, signup flow, pricing, authentication, and 30 more developer resources.'
random_paper: 32
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Zazzle API Rules
  rule_count: 57
  severity_counts:
    error: 53
    hint: 0
    info: 1
    warn: 3
  slug: zazzle-rules
score:
  band: thin
  composite: 30.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.43
      facet: regulatory
      mean: 15.1
      score: 24.6
      weight: 0.15
    base: 29.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.85
  coverage:
    artifact_dirs: 30
    catalog_earned: 44.5
    catalog_earned_first_party: 0.0
    catalog_gap: 70.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 18.2
    contract_quality: 31.1
    developer_ergonomics: 43.6
    discoverability: 71.4
    operational_transparency: 4.8
  previous_composite: 30.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 2
      marker_coverage: 100.0
      total: 3
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/zazzle/zazzle-2026-09-02T171459.png
security:
- kind: authentication
  name: Zazzle Authentication
  slug: zazzle-authentication
  summary_line: apiKey · 4 schemes
- kind: domain-security
  name: Zazzle Domain Security
  slug: zazzle-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Zazzle Vulnerability Disclosure
  slug: zazzle-vulnerability-disclosure
  summary_line: Hackerone · contact published
skill_count: 2
skills:
- name: Create a purchasable Zazzle product from a template
  slug: zazzle-create-product-from-template
  url: https://artifacts.apis.io/zazzle/skills/zazzle-create-product-from-template.md
- name: Pull, acknowledge, and ship a Zazzle Maker order
  slug: zazzle-maker-order-fulfillment
  url: https://artifacts.apis.io/zazzle/skills/zazzle-maker-order-fulfillment.md
slug: zazzle
tags:
- Company
- E-Commerce
- Marketplace
- Print on Demand
- Manufacturing
- Retail
- Affiliates
- Custom Products
- Order Management
- Shipping
website: https://www.zazzle.com/
---
