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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 25
  human_in_the_loop: 2
  name: True Fit Agentic Access
  operation_count: 59
  slug: true-fit-agentic-access
  summary_line: 59 operations · 25 acting · 2 human-in-the-loop
api_count: 2
apis:
- description: 'Two-endpoint data API that packages True Fit machine-learning assets for a retailer partner: a Metadata endpoint returning the descriptor of the current weekly 360 Member View file (client id, created'
  name: True Fit 360 Member View API
  slug: 360-member-view-api
- baseURL: https://partner.truefitcorp.com/api
  baseurl_source: declared
  description: Provide session information for more advanced reporting.
  name: True Fit Analytics API
  slug: true-fit-analytics-api
- baseURL: https://partner.truefitcorp.com/api
  baseurl_source: declared
  description: Endpoints to allow saving and logging in to a True Fit account.
  name: True Fit Auth API
  slug: true-fit-auth-api
- baseURL: https://partner.truefitcorp.com/api
  baseurl_source: declared
  description: The bra sizes that are available to choose from for the bra size measurement on a Women's profile.
  name: True Fit Bra Sizes API
  slug: true-fit-bra-sizes-api
- baseURL: https://partner.truefitcorp.com/api
  baseurl_source: declared
  description: The brands that are available to choose from when entering a reference closet item.
  name: True Fit Brands API
  slug: true-fit-brands-api
- baseURL: https://partner.truefitcorp.com/api
  baseurl_source: declared
  description: An endpoint for tracking checkout events.
  name: True Fit Checkout API
  slug: true-fit-checkout-api
- baseURL: https://partner.truefitcorp.com/api
  baseurl_source: declared
  description: Information about the profile's closet.
  name: True Fit Closet API
  slug: true-fit-closet-api
- baseURL: https://partner.truefitcorp.com/api
  baseurl_source: declared
  description: Retrieve True Fit powered product recommendations for the shopper profile.
  name: True Fit Discovery Recommendation API
  slug: true-fit-discovery-recommendation-api
- baseURL: https://partner.truefitcorp.com/api
  baseurl_source: declared
  description: Retrieve True Fit powered size recommendations for a profile.
  name: True Fit Recommendation API
  slug: true-fit-fit-recommendation-api
- baseURL: https://partner.truefitcorp.com/api
  baseurl_source: declared
  description: Establishing a True Fit user for one of your users.
  name: True Fit Identity API
  slug: true-fit-identity-api
- baseURL: https://partner.truefitcorp.com/api
  baseurl_source: declared
  description: The available inseam lengths to choose from for the inseam measurement on a profile.
  name: True Fit Inseams API
  slug: true-fit-inseams-api
- baseURL: https://partner.truefitcorp.com/api
  baseurl_source: declared
  description: Body measurements attached to a profile.
  name: True Fit Measurements API
  slug: true-fit-measurements-api
- baseURL: https://partner.truefitcorp.com/api
  baseurl_source: declared
  description: Retrieve normalized sizes for the shopper profile.
  name: True Fit Normalized Sizes API
  slug: true-fit-normalized-sizes-api
- baseURL: https://partner.truefitcorp.com/api
  baseurl_source: declared
  description: An endpoint for rating discovery recommendations.
  name: True Fit Product Ratings API
  slug: true-fit-product-ratings-api
- baseURL: https://partner.truefitcorp.com/api
  baseurl_source: declared
  description: The products available at a store.
  name: True Fit Products API
  slug: true-fit-products-api
- baseURL: https://partner.truefitcorp.com/api
  baseurl_source: declared
  description: Information about the person being shopped for.
  name: True Fit Profile API
  slug: true-fit-profile-api
- baseURL: https://partner.truefitcorp.com/api
  baseurl_source: declared
  description: Creating and managing fit profiles belonging to a partner user.
  name: True Fit Profiles API
  slug: true-fit-profiles-api
- baseURL: https://partner.truefitcorp.com/api
  baseurl_source: declared
  description: Size recommendations and general fit guidance for retailer products.
  name: True Fit Recommendations API
  slug: true-fit-recommendations-api
- baseURL: https://partner.truefitcorp.com/api
  baseurl_source: declared
  description: The sizes that are available to choose from when entering a reference closet item.
  name: True Fit Sizes API
  slug: true-fit-sizes-api
- baseURL: https://partner.truefitcorp.com/api
  baseurl_source: declared
  description: The available sleeve lengths to choose from for the sleeve length measurement on a profile.
  name: True Fit Sleeve Lengths API
  slug: true-fit-sleeve-lengths-api
- baseURL: https://partner.truefitcorp.com/api
  baseurl_source: declared
  description: The style attributes available for particular ageGroup, gender, category and optional class combination.
  name: True Fit Style Attributes API
  slug: true-fit-style-attributes-api
- baseURL: https://partner.truefitcorp.com/api
  baseurl_source: declared
  description: A token is used to identify requests from a device and associate the requests with a session. As the user interacts with True Fit, the token will update. The most recent token returned by True Fit sho
  name: True Fit Token API
  slug: true-fit-token-api
artifact_total: 52
collections:
- collection_type: open
  name: True Fit - Consumer Analytics API
  slug: open-true-fit-analytics-api
- collection_type: open
  name: True Fit - Consumer Auth API
  slug: open-true-fit-auth-api
- collection_type: open
  name: True Fit - Consumer Bra Sizes API
  slug: open-true-fit-bra-sizes-api
- collection_type: open
  name: True Fit - Consumer Brands API
  slug: open-true-fit-brands-api
- collection_type: open
  name: True Fit - Consumer Checkout API
  slug: open-true-fit-checkout-api
- collection_type: open
  name: True Fit Closet API
  slug: open-true-fit-closet-api
- collection_type: open
  name: True Fit - Consumer Discovery Recommendation API
  slug: open-true-fit-discovery-recommendation-api
- collection_type: open
  name: True Fit - Consumer Fit Recommendation API
  slug: open-true-fit-fit-recommendation-api
- collection_type: open
  name: True Fit Partner Identity API
  slug: open-true-fit-identity-api
- collection_type: open
  name: True Fit - Consumer Inseams API
  slug: open-true-fit-inseams-api
- collection_type: open
  name: True Fit Partner Measurements API
  slug: open-true-fit-measurements-api
- collection_type: open
  name: True Fit - Consumer Normalized Sizes API
  slug: open-true-fit-normalized-sizes-api
- collection_type: open
  name: True Fit - Consumer Product Ratings API
  slug: open-true-fit-product-ratings-api
- collection_type: open
  name: True Fit - Consumer Products API
  slug: open-true-fit-products-api
- collection_type: open
  name: True Fit - Consumer Profile API
  slug: open-true-fit-profile-api
- collection_type: open
  name: True Fit Partner Profiles API
  slug: open-true-fit-profiles-api
- collection_type: open
  name: True Fit Partner Recommendations API
  slug: open-true-fit-recommendations-api
- collection_type: open
  name: True Fit - Consumer Sizes API
  slug: open-true-fit-sizes-api
- collection_type: open
  name: True Fit - Consumer Sleeve Lengths API
  slug: open-true-fit-sleeve-lengths-api
- collection_type: open
  name: True Fit - Consumer Style Attributes API
  slug: open-true-fit-style-attributes-api
- collection_type: open
  name: True Fit - Consumer Token API
  slug: open-true-fit-token-api
common:
- group: commercial
  title: ''
  type: Pricing
  url: https://www.truefit.com/
- group: commercial
  href: https://artifacts.apis.io/true-fit/plans/true-fit-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/true-fit-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/true-fit/overlays/true-fit-consumer-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/true-fit-consumer-api-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/true-fit/agentic-access/true-fit-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/true-fit-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/true-fit/security/true-fit-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/true-fit-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/true-fit/authentication/true-fit-authentication.yml
  title: ''
  type: Authentication
  url: authentication/true-fit-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.truefit.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://techdocs.truefitcorp.com/
- group: docs
  title: ''
  type: Documentation
  url: https://techdocs.truefitcorp.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://techdocs.truefitcorp.com/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://techdocs.truefitcorp.com/docs/product-detail-page-integration
- group: operate
  title: ''
  type: Support
  url: https://www.truefit.com/support
- group: company
  title: ''
  type: Blog
  url: https://www.truefit.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.truefit.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.truefit.com/privacy-policy-and-choices
- group: other
  title: Shopify App Store listing
  type: Marketplace
  url: https://apps.shopify.com/truefit
- group: docs
  title: Fit Intelligence technical specification
  type: TechnicalSpecification
  url: https://www.truefit.com/fit-intelligence-spec
- group: auth
  title: GDPR FAQ
  type: Compliance
  url: https://www.truefit.com/gdpr-faq
- group: auth
  title: US state privacy disclosures
  type: PrivacyDisclosures
  url: https://www.truefit.com/us-state-privacy-disclosures
- group: operate
  title: ''
  type: StatusPage
  url: https://status.truefit.com/
- group: operate
  title: ''
  type: ChangeLog
  url: https://techdocs.truefitcorp.com/changelog
- group: operate
  href: https://artifacts.apis.io/true-fit/changelog/true-fit-changelog.yml
  title: True Fit changelog (captured)
  type: ChangeLog
  url: changelog/true-fit-changelog.yml
- group: design
  href: https://artifacts.apis.io/true-fit/lifecycle/true-fit-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/true-fit-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/true-fit/conventions/true-fit-conventions.yml
  title: ''
  type: Conventions
  url: conventions/true-fit-conventions.yml
- group: design
  href: https://artifacts.apis.io/true-fit/conformance/true-fit-conformance.yml
  title: ''
  type: Conformance
  url: conformance/true-fit-conformance.yml
- group: design
  href: https://artifacts.apis.io/true-fit/errors/true-fit-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/true-fit-problem-types.yml
- group: design
  href: https://artifacts.apis.io/true-fit/errors/true-fit-error-codes.yml
  title: ''
  type: ErrorCodes
  url: errors/true-fit-error-codes.yml
- group: build
  href: https://artifacts.apis.io/true-fit/packages/true-fit-packages.yml
  title: ''
  type: Packages
  url: packages/true-fit-packages.yml
- group: build
  href: https://artifacts.apis.io/true-fit/packages/true-fit-packages.yml
  title: ''
  type: SDKs
  url: packages/true-fit-packages.yml
- group: other
  title: tf-integration.js loader
  type: CDN
  url: https://cdn.truefitcorp.com/fitrec/global/js/tf-integration.js
- group: design
  href: https://artifacts.apis.io/true-fit/components/true-fit-components.yml
  title: ''
  type: Components
  url: components/true-fit-components.yml
- group: start
  href: https://artifacts.apis.io/true-fit/sandbox/true-fit-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/true-fit-sandbox.yml
- group: design
  href: https://artifacts.apis.io/true-fit/data-model/true-fit-data-model.yml
  title: ''
  type: DataModel
  url: data-model/true-fit-data-model.yml
- group: agent
  href: https://artifacts.apis.io/true-fit/mcp/true-fit-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/true-fit-mcp.yml
- group: build
  href: https://artifacts.apis.io/true-fit/mcp/true-fit-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/true-fit-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/true-fit/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/true-fit/llms/true-fit-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/true-fit-llms.txt
- group: agent
  href: https://artifacts.apis.io/true-fit/llms/true-fit-techdocs-llms.txt
  title: Integration documentation llms.txt
  type: LLMsTxt
  url: llms/true-fit-techdocs-llms.txt
- group: other
  href: https://artifacts.apis.io/true-fit/well-known/true-fit-robots.txt
  title: robots.txt Content-Signal (ai-train=no, search=yes, ai-input=no)
  type: ContentSignal
  url: well-known/true-fit-robots.txt
- group: other
  href: https://artifacts.apis.io/true-fit/privacy/true-fit-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/true-fit-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/true-fit/compliance/true-fit-compliance.yml
  title: ''
  type: Attestations
  url: compliance/true-fit-compliance.yml
created: '2026-08-05'
description: True Fit Corporation is an AI-powered fit and sizing intelligence platform for apparel and footwear ecommerce. Its Fashion Genome dataset is built on roughly two decades of real purchase-and-return outcomes across 100M+ registered shoppers, 60M unique products and 91K+ brands, and powers size recommendations, fit confidence scores, cross-brand size calibration and shopper fit profiles. True Fit ships as a product-detail-page JavaScript widget, a Shopify app, native iOS/Android/React Native SDKs, a documented Partner REST API and Consumer REST API, a 360 Member View data API, and a Fit Intelligence Layer exposed to AI agents over the Model Context Protocol.
finops:
- has_sources: true
  method: derived
  name: True Fit Finops
  primary_unit: ''
  service_category: ''
  slug: true-fit-finops
  template: true
image: https://cdn.prod.website-files.com/64ee50f98275d03e3242bdef/69d410679088692a9df73243_256px%20webclip.png
layout: provider
modified: '2026-09-16'
name: True Fit
nav: Providers
network: true
overview: 'True Fit publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 22 APIs, including Analytics API, Auth API, Bra Sizes API, and 19 more. Tagged areas include Company, Fit and Sizing, Apparel, Footwear, and Retail.


  The True Fit catalog on APIs.io includes 1 Spectral governance ruleset.


  True Fit''s developer surface includes pricing, authentication, documentation, API reference, getting-started guide, support, engineering blog, and 34 more developer resources.'
plans:
- name: True Fit Plans Pricing
  plan_count: 0
  slug: true-fit-plans-pricing
random_paper: 16
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: True Fit API Rules
  rule_count: 58
  severity_counts:
    error: 43
    hint: 0
    info: 1
    warn: 14
  slug: true-fit-rules
score:
  band: developing
  composite: 46.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.16
      facet: regulatory
      mean: 15.1
      score: 22.8
      weight: 0.15
    - against: peer mean
      contribution: 0.4
      facet: upsert
      mean: 7.06
      score: 11.1
      weight: 0.1
    base: 45.39
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.95
  coverage:
    artifact_dirs: 37
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 18.2
    contract_quality: 48.8
    developer_ergonomics: 61.0
    discoverability: 73.2
    operational_transparency: 26.2
  previous_composite: 46.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 23.8
      derived: 0
      marker_coverage: 0.0
      total: 21
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 11.1
screenshot: https://apis.io/screenshots/true-fit/true-fit-2026-08-17T082444.png
security:
- kind: authentication
  name: True Fit Authentication
  slug: true-fit-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: True Fit Domain Security
  slug: true-fit-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: Answer "does this run small?" with no shopper profile
  slug: true-fit-anonymous-fit-guidance
  url: https://artifacts.apis.io/true-fit/skills/true-fit-anonymous-fit-guidance.md
- name: Manage a shopper's fit profile, measurements and closet
  slug: true-fit-manage-fit-profile
  url: https://artifacts.apis.io/true-fit/skills/true-fit-manage-fit-profile.md
- name: Size a shopper for a retailer product
  slug: true-fit-size-a-shopper
  url: https://artifacts.apis.io/true-fit/skills/true-fit-size-a-shopper.md
slug: true-fit
tags:
- Company
- Fit and Sizing
- Apparel
- Footwear
- Retail
- E-Commerce
- Recommendations
- Personalization
- Artificial Intelligence
- Agentic Commerce
- MCP
website: https://www.truefit.com/
---
