---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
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
    error_semantics: documented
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
  score: 24.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: Florist One Agentic Access
  operation_count: 12
  slug: florist-one-agentic-access
  summary_line: 12 operations · 5 acting
api_count: 1
apis:
- description: Florist One provides a free REST API for searching available flower products, retrieving product details and imagery, placing orders for delivery through the Florist One network, and checking order st
  name: Florist One API
  slug: florist-one-api
- baseURL: https://www.floristone.com/api/rest
  baseurl_source: declared
  description: The Affiliate API from Florist One — 1 operation(s) for affiliate.
  name: Florist One Affiliate API
  slug: florist-one-affiliate-api
- baseURL: https://www.floristone.com/api/rest
  baseurl_source: declared
  description: The FlowerShop API from Florist One — 5 operation(s) for flowershop.
  name: Florist One FlowerShop API
  slug: florist-one-flowershop-api
- baseURL: https://www.floristone.com/api/rest
  baseurl_source: declared
  description: The GiftBaskets API from Florist One — 3 operation(s) for giftbaskets.
  name: Florist One GiftBaskets API
  slug: florist-one-giftbaskets-api
- baseURL: https://www.floristone.com/api/rest
  baseurl_source: declared
  description: The Shopping Cart API from Florist One — 1 operation(s) for shopping cart.
  name: Florist One Shopping Cart API
  slug: florist-one-shopping-cart-api
artifact_total: 20
collections:
- collection_type: open
  name: Florist One REST Affiliate API
  slug: open-florist-one-affiliate-api
- collection_type: open
  name: Florist One REST Affiliate FlowerShop API
  slug: open-florist-one-flowershop-api
- collection_type: open
  name: Florist One REST Affiliate GiftBaskets API
  slug: open-florist-one-giftbaskets-api
- collection_type: open
  name: Florist One REST Affiliate ShoppingCart API
  slug: open-florist-one-shoppingcart-api
- collection_type: open
  name: Florist One REST API
  slug: open-florist-one
common:
- group: other
  href: https://artifacts.apis.io/florist-one/capabilities/florist-one-capability-edges.yml
  title: Florist One Business Capability Map
  type: CapabilityMap
  url: capabilities/florist-one-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/florist-one/finops/florist-one-finops.yml
  title: ''
  type: FinOps
  url: finops/florist-one-finops.yml
- group: other
  href: https://artifacts.apis.io/florist-one/overlays/florist-one-shoppingcart-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/florist-one-shoppingcart-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/florist-one/agentic-access/florist-one-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/florist-one-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/florist-one/security/florist-one-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/florist-one-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/florist-one/authentication/florist-one-authentication.yml
  title: ''
  type: Authentication
  url: authentication/florist-one-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/FloristOne
- group: company
  title: ''
  type: Website
  url: https://www.floristone.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.floristone.com/api/
- group: other
  title: ''
  type: TechnicalInformation
  url: https://www.floristone.com/api/technical-information/
- group: operate
  title: ''
  type: FAQ
  url: https://www.floristone.com/api/flowers-api-faq/
- group: operate
  title: ''
  type: Contact
  url: https://www.floristone.com/api/api-contact/
- group: build
  href: https://artifacts.apis.io/florist-one/packages/florist-one-packages.yml
  title: ''
  type: Packages
  url: packages/florist-one-packages.yml
- group: agent
  href: https://artifacts.apis.io/florist-one/mcp/florist-one-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/florist-one-mcp.yml
- group: agent
  href: https://artifacts.apis.io/florist-one/llms/florist-one-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/florist-one-llms.txt
- group: design
  href: https://artifacts.apis.io/florist-one/conformance/florist-one-conformance.yml
  title: ''
  type: Conformance
  url: conformance/florist-one-conformance.yml
- group: design
  href: https://artifacts.apis.io/florist-one/errors/florist-one-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/florist-one-problem-types.yml
- group: design
  href: https://artifacts.apis.io/florist-one/lifecycle/florist-one-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/florist-one-lifecycle.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://www.floristone.com/api/print_api_legal/
- group: design
  href: https://artifacts.apis.io/florist-one/conventions/florist-one-conventions.yml
  title: ''
  type: Conventions
  url: conventions/florist-one-conventions.yml
- group: design
  href: https://artifacts.apis.io/florist-one/data-model/florist-one-data-model.yml
  title: ''
  type: DataModel
  url: data-model/florist-one-data-model.yml
- group: agent
  href: https://artifacts.apis.io/florist-one/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/florist-one/plans/florist-one-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/florist-one-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/florist-one/rate-limits/florist-one-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/florist-one-rate-limits.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.floristone.com/api/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.floristone.com/api/how-it-works/
- group: operate
  title: ''
  type: Support
  url: https://www.floristone.com/api/api-contact/
- group: start
  title: ''
  type: SignUp
  url: https://www.floristone.com/api/api-signup/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.floristone.com/api/print_api_legal/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.floristone.com/privacy/
- group: commercial
  href: https://artifacts.apis.io/florist-one/terms/florist-one-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/florist-one-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/florist-one/privacy/florist-one-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/florist-one-privacy-policy.yml
- group: operate
  href: https://artifacts.apis.io/florist-one/deprecation/florist-one-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/florist-one-deprecation-policy.yml
- group: other
  href: https://artifacts.apis.io/florist-one/eligibility/florist-one-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/florist-one-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/florist-one/ai-preferences/florist-one-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/florist-one-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/florist-one/data-license/florist-one-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/florist-one-data-license.yml
created: '2025-02-24'
description: Florist One is an online flower delivery service that specializes in creating and delivering floral arrangements through a network of local florists across the United States and Canada. Florist One offers a free REST web service that lets developers integrate flower products, ordering, and delivery into their own applications. The API is documented for use from any common web language including Java, PHP, ASP.NET, JavaScript, Node, Python, Perl, Ruby, and ColdFusion.
finops:
- has_sources: true
  method: derived
  name: Florist One Finops
  primary_unit: ''
  service_category: ''
  slug: florist-one-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/florist-one.png
layout: provider
modified: '2026-09-10'
name: Florist One
nav: Providers
network: true
overview: 'Florist One publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Affiliate API, FlowerShop API, GiftBaskets API, and 2 more. Tagged areas include Delivery, E-Commerce, Florists, Flowers, and Gifts.


  The Florist One catalog on APIs.io includes 1 Spectral governance ruleset.


  Florist One''s developer surface includes authentication, documentation, FAQ, getting-started guide, support, signup flow, and 30 more developer resources.'
plans:
- name: Florist One Plans Pricing
  plan_count: 1
  slug: florist-one-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 0
  name: Florist One Rate Limits
  slug: florist-one-rate-limits
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: Florist One API Rules
  rule_count: 42
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 1
  slug: florist-one-rules
score:
  band: developing
  composite: 44.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 44.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.65
  coverage:
    artifact_dirs: 37
    catalog_earned: 49.5
    catalog_earned_first_party: 8.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 59.6
    contract_governance: 13.6
    contract_quality: 51.3
    developer_ergonomics: 48.3
    discoverability: 66.1
    operational_transparency: 16.7
  previous_composite: 44.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/florist-one/florist-one-2026-10-11T185241.png
security:
- kind: authentication
  name: Florist One Authentication
  slug: florist-one-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Florist One Domain Security
  slug: florist-one-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 3
skills:
- name: Browse and price Florist One flowers
  slug: florist-one-browse-and-price-flowers
  url: https://artifacts.apis.io/florist-one/skills/florist-one-browse-and-price-flowers.md
- name: Manage a Florist One shopping cart
  slug: florist-one-manage-a-shopping-cart
  url: https://artifacts.apis.io/florist-one/skills/florist-one-manage-a-shopping-cart.md
- name: Place and track a Florist One flower order
  slug: florist-one-place-and-track-a-flower-order
  url: https://artifacts.apis.io/florist-one/skills/florist-one-place-and-track-a-flower-order.md
slug: florist-one
tags:
- Delivery
- E-Commerce
- Florists
- Flowers
- Gifts
website: https://www.floristone.com/
---
