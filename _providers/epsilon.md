---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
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
  score: 30.0
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: Serves brand-page content modules for retailer-hosted brand landing pages. A retailer routes /brands/{slug} on its own domain, calls POST /ads/v3/brand-pages on its assigned regional Epsilon RMN ads h
  name: Epsilon Retail Media Brand Pages API
  slug: epsilon-retail-media-brand-pages-api
- baseURL: https://integration-{tenant}.citrusad.com/v1
  baseurl_source: declared
  description: The Ads API from Epsilon — 2 operation(s) for ads.
  name: Epsilon Ads API
  slug: epsilon-ads-api
- baseURL: https://integration-{tenant}.citrusad.com/v1
  baseurl_source: declared
  description: The Catalog Products API from Epsilon — 2 operation(s) for catalog products.
  name: Epsilon Catalog Products API
  slug: epsilon-catalog-products-api
- baseURL: https://integration-{tenant}.citrusad.com/v1
  baseurl_source: declared
  description: The Catalogs API from Epsilon — 1 operation(s) for catalogs.
  name: Epsilon Catalogs API
  slug: epsilon-catalogs-api
- baseURL: https://integration-{tenant}.citrusad.com/v1
  baseurl_source: declared
  description: The crossSellCategory API from Epsilon — 2 operation(s) for crosssellcategory.
  name: Epsilon Cross Sell Category API
  slug: epsilon-crosssellcategory-api
- baseURL: https://integration-{tenant}.citrusad.com/v1
  baseurl_source: declared
  description: The Customers API from Epsilon — 3 operation(s) for customers.
  name: Epsilon Customers API
  slug: epsilon-customers-api
- baseURL: https://integration-{tenant}.citrusad.com/v1
  baseurl_source: declared
  description: The filterMapping API from Epsilon — 2 operation(s) for filtermapping.
  name: Epsilon Filter Mapping API
  slug: epsilon-filtermapping-api
- baseURL: https://integration-{tenant}.citrusad.com/v1
  baseurl_source: declared
  description: The Orders API from Epsilon — 2 operation(s) for orders.
  name: Epsilon Orders API
  slug: epsilon-orders-api
artifact_total: 20
collections:
- collection_type: open
  name: CrossSellCategory API
  slug: open-epsilon-retail-media-cross-sell-category
- collection_type: open
  name: Citrus filter-mapping API
  slug: open-epsilon-retail-media-filter-mapping
- collection_type: open
  name: Epsilon Retail Media Integration API
  slug: open-epsilon-retail-media-integration
common:
- group: other
  href: https://artifacts.apis.io/epsilon/capabilities/epsilon-capability-edges.yml
  title: Epsilon Business Capability Map
  type: CapabilityMap
  url: capabilities/epsilon-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/epsilon/overlays/epsilon-retail-media-integration-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/epsilon-retail-media-integration-overlay.yaml
- group: other
  href: https://artifacts.apis.io/epsilon/overlays/epsilon-retail-media-filter-mapping-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/epsilon-retail-media-filter-mapping-overlay.yaml
- group: other
  href: https://artifacts.apis.io/epsilon/overlays/epsilon-retail-media-cross-sell-category-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/epsilon-retail-media-cross-sell-category-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/epsilon/security/epsilon-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/epsilon-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://epsilon.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.citrusad.com/integration/reference/overview
- group: docs
  title: ''
  type: Documentation
  url: https://developers.citrusad.com/integration/reference/api-overview
- group: docs
  title: ''
  type: APIReference
  url: https://developers.citrusad.com/integration/reference/generate
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.citrusad.com/integration/reference/before-you-start
- group: operate
  title: ''
  type: Support
  url: https://help-center.peoplecloud.epsilon.com/
- group: company
  title: ''
  type: Blog
  url: https://www.epsilon.com/us/insights/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://legal.epsilon.com/us/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://legal.epsilon.com/global-privacy-policies
- group: agent
  href: https://artifacts.apis.io/epsilon/llms/epsilon-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/epsilon-llms.txt
- group: agent
  href: https://artifacts.apis.io/epsilon/well-known/epsilon-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/epsilon-well-known.yml
- group: other
  title: ''
  type: APICatalog
  url: https://developers.citrusad.com/.well-known/api-catalog
- group: auth
  href: https://artifacts.apis.io/epsilon/authentication/epsilon-authentication.yml
  title: ''
  type: Authentication
  url: authentication/epsilon-authentication.yml
- group: design
  href: https://artifacts.apis.io/epsilon/conventions/epsilon-conventions.yml
  title: ''
  type: Conventions
  url: conventions/epsilon-conventions.yml
- group: design
  href: https://artifacts.apis.io/epsilon/errors/epsilon-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/epsilon-problem-types.yml
- group: design
  href: https://artifacts.apis.io/epsilon/lifecycle/epsilon-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/epsilon-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/epsilon/conformance/epsilon-conformance.yml
  title: ''
  type: Conformance
  url: conformance/epsilon-conformance.yml
- group: design
  href: https://artifacts.apis.io/epsilon/data-model/epsilon-data-model.yml
  title: ''
  type: DataModel
  url: data-model/epsilon-data-model.yml
- group: start
  href: https://artifacts.apis.io/epsilon/sandbox/epsilon-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/epsilon-sandbox.yml
- group: build
  href: https://artifacts.apis.io/epsilon/packages/epsilon-packages.yml
  title: ''
  type: Packages
  url: packages/epsilon-packages.yml
- group: commercial
  href: https://artifacts.apis.io/epsilon/plans/epsilon-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/epsilon-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/epsilon/rate-limits/epsilon-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/epsilon-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/epsilon/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: commercial
  href: https://artifacts.apis.io/epsilon/terms/epsilon-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/epsilon-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/epsilon/eligibility/epsilon-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/epsilon-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/epsilon/ai-preferences/epsilon-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/epsilon-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/epsilon/data-license/epsilon-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/epsilon-data-license.yml
created: '2026-08-12'
description: Epsilon is a Publicis Groupe marketing and advertising technology company that operates identity-led, data-driven marketing across paid, owned and earned channels. Its public, machine-readable API surface sits almost entirely inside Epsilon Retail Media (the platform built on CitrusAd, which Publicis acquired in 2021 and folded into Epsilon), whose developer hub at developers.citrusad.com publishes an Integration API for syncing catalogs, products, customers and orders and for generating product, banner and Banner X ads; a Filter Mapping API; a Cross-Sell Category API; and a Brand Pages API served from regional *.rmn.dotomi.com hosts. Epsilon also runs Epsilon PeopleCloud (loyalty, CRM, digital media) and CORE Private Exchange for publishers, but neither publishes a public machine-readable contract. API access is provisioned by a Technical Account Manager rather than self-service signup.
finops:
- has_sources: true
  method: derived
  name: Epsilon Finops
  primary_unit: ''
  service_category: ''
  slug: epsilon-finops
  template: true
image: https://www.epsilon.com/images/logos/epsilon-og-image.png
layout: provider
modified: '2026-08-12'
name: Epsilon
nav: Providers
network: true
overview: 'Epsilon publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Ads API, Catalog Products API, Catalogs API, and 5 more. Tagged areas include Company, Marketing, Advertising, Retail Media, and AdTech.


  The Epsilon catalog on APIs.io includes 1 Spectral governance ruleset.


  Epsilon''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, authentication, sandbox, and 25 more developer resources.'
plans:
- name: Epsilon Plans Pricing
  plan_count: 0
  slug: epsilon-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 0
  name: Epsilon Rate Limits
  slug: epsilon-rate-limits
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: Epsilon API Rules
  rule_count: 45
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 2
  slug: epsilon-rules
score:
  band: developing
  composite: 46.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 44.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.33
  coverage:
    artifact_dirs: 36
    catalog_earned: 44.5
    catalog_earned_first_party: 0.0
    catalog_gap: 70.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 31.8
    contract_quality: 51.7
    developer_ergonomics: 64.5
    discoverability: 89.3
    operational_transparency: 0.0
  previous_composite: 46.3
  provenance:
    conformance: first-party
    contracts:
      callable: 0.0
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
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/epsilon/epsilon-2026-09-02T145416.png
security:
- kind: authentication
  name: Epsilon Authentication
  slug: epsilon-authentication
  summary_line: apiKey/http-basic/oauth2/jwt-bearer · 4 schemes
- kind: domain-security
  name: Epsilon Domain Security
  slug: epsilon-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
skill_count: 3
skills:
- name: epsilon-onboard-retail-media-catalog
  slug: epsilon-onboard-retail-media-catalog
  url: https://artifacts.apis.io/epsilon/skills/epsilon-onboard-retail-media-catalog.md
- name: epsilon-serve-and-attribute-ads
  slug: epsilon-serve-and-attribute-ads
  url: https://artifacts.apis.io/epsilon/skills/epsilon-serve-and-attribute-ads.md
- name: epsilon-target-audiences-and-placements
  slug: epsilon-target-audiences-and-placements
  url: https://artifacts.apis.io/epsilon/skills/epsilon-target-audiences-and-placements.md
slug: epsilon
tags:
- Company
- Marketing
- Advertising
- Retail Media
- AdTech
- Identity Resolution
- Customer Data
- Loyalty
- Retail
- Publicis Groupe
website: https://epsilon.com/
---
