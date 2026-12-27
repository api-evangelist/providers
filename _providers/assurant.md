---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Assurant Agentic Access
  operation_count: 5
  slug: assurant-agentic-access
  summary_line: 5 operations · 2 acting
api_count: 1
apis:
- description: The Assurant Global Housing API provides property management companies and housing partners with programmatic access to insurance products including renter's insurance, lender-placed insurance, and pr
  name: Assurant Global Housing API
  slug: global-housing-api
- baseURL: https://api-prod.portal.assurant.com
  baseurl_source: declared
  description: Claims filing and management
  name: Assurant Claims API
  slug: assurant-claims-api
- baseURL: https://api-prod.portal.assurant.com
  baseurl_source: declared
  description: Customer enrollment operations
  name: Assurant Enrollments API
  slug: assurant-enrollments-api
- baseURL: https://api-prod.portal.assurant.com
  baseurl_source: declared
  description: Insurance policy management
  name: Assurant Policies API
  slug: assurant-policies-api
- baseURL: https://api-prod.portal.assurant.com
  baseurl_source: declared
  description: Insurance product catalog
  name: Assurant Products API
  slug: assurant-products-api
artifact_total: 29
collections:
- collection_type: open
  name: Assurant APEX Embedded Insurance API
  slug: open-assurant-apex-insurance-api
- collection_type: open
  name: Assurant APEX Embedded Insurance Claims API
  slug: open-assurant-claims-api
- collection_type: open
  name: Assurant APEX Embedded Insurance Claims Enrollments API
  slug: open-assurant-enrollments-api
- collection_type: open
  name: Assurant APEX Embedded Insurance Claims Policies API
  slug: open-assurant-policies-api
- collection_type: open
  name: Assurant APEX Embedded Insurance Claims Products API
  slug: open-assurant-products-api
common:
- group: commercial
  href: https://artifacts.apis.io/assurant/plans/assurant-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/assurant-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/assurant/rate-limits/assurant-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/assurant-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/assurant/finops/assurant-finops.yml
  title: ''
  type: FinOps
  url: finops/assurant-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.assurant.com/newsroom
- group: company
  title: ''
  type: Website
  url: https://www.assurant.com/
- group: other
  href: https://artifacts.apis.io/assurant/capabilities/assurant-capability-edges.yml
  title: Assurant Business Capability Map
  type: CapabilityMap
  url: capabilities/assurant-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/assurant/agentic-access/assurant-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/assurant-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/assurant/security/assurant-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/assurant-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/assurant/authentication/assurant-authentication.yml
  title: ''
  type: Authentication
  url: authentication/assurant-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/assurantlabs
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/assurant
- group: start
  title: Assurant Website
  type: Portal
  url: https://www.assurant.com/
- group: start
  title: APEX Partner Platform
  type: Portal
  url: https://www.assurant.com/partner-with-us/apex
- group: start
  title: Partner with Assurant
  type: Signup
  url: https://www.assurant.com/partner-with-us/apex
created: '2024-01-15'
description: Assurant is a global provider of lifestyle and housing solutions that help people thrive in a connected world. The company provides protection products and services including device protection, renter's insurance, auto F&I products, and connected living services. Assurant's APEX (Assurant Product Experience Exchange) platform provides embedded insurance APIs that enable partners to integrate protection products, claims management, and diagnostics directly into their workflows and customer experiences. The APEX platform supports 99.95% uptime and covers multiple product lines across technology, real estate, auto, and retail industries.
features:
- description: APIs for embedding smartphone, tablet, and consumer electronics protection programs directly into carrier, retailer, and OEM customer experiences.
  name: Embedded Device Protection
- description: End-to-end claims management APIs supporting claim filing, status tracking, device diagnostics, and repair/replacement fulfillment.
  name: Claims Management
- description: API integration for embedding renter's insurance enrollment, policy management, and claims into property management platforms.
  name: Renter's Insurance
- description: Finance and insurance product APIs for automotive dealers including vehicle service contracts, GAP insurance, and protection products.
  name: Auto F&I Products
- description: Smart home device protection and tech support service APIs for connected device ecosystems.
  name: Connected Living Services
finops:
- has_sources: false
  method: generated
  name: Assurant Finops
  primary_unit: request
  service_category: API
  slug: assurant-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/assurant.png
integrations:
- description: Integration with mobile carrier billing and CRM systems for device protection plan enrollment and premium collection.
  name: Carrier Billing Systems
- description: Integration with property management software including Yardi, RealPage, and AppFolio for renter's insurance programs.
  name: Property Management Platforms
- description: Integration with automotive DMS platforms for F&I product enrollment and vehicle protection program management.
  name: Dealer Management Systems
layout: provider
modified: '2026-10-06'
name: Assurant
nav: Providers
network: true
overview: 'Assurant publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Claims API, Enrollments API, Policies API, and 2 more. Tagged areas include Insurance, Device Protection, Embedded Insurance, Housing, and Claims.


  The Assurant catalog on APIs.io includes 1 Spectral governance ruleset.


  Assurant''s developer surface includes engineering blog, authentication, developer portal, signup flow, and 10 more developer resources.'
plans:
- name: Assurant Plans Pricing
  plan_count: 3
  slug: assurant-plans-pricing
press:
- date: ''
  title: 'Consumers Trade Up for AI: Assurant Reports Record ...'
  url: https://www.businesswire.com/news/home/20251204879367/en/Consumers-Trade-Up-for-AI-Assurant-Reports-Record-%241.59-Billion-Returned-in-Third-Quarter-Through-Mobile-Trade-In-Programs
- date: ''
  title: News & Insights
  url: https://www.assurant.ca/news-insights
- date: ''
  title: Hello, Las Vegas! The Assurant team has arrived at CES ...
  url: https://www.facebook.com/AssurantInc/posts/hello-las-vegas-the-assurant-team-has-arrived-at-ces-2026-and-is-ready-to-share-/1321253986709533/
- date: ''
  title: Insurance & Tech Industry Insights | Assurant Research Hub
  url: https://www.assurant.com/industry-insights
- date: ''
  title: 'Building Trust in Enterprise AI: a Human-Centric Approach'
  url: https://www.assurant.com/news-insights/articles/human-approach-to-enterprise-ai
random_paper: 1
rate_limits:
- limit_count: 5
  name: Assurant Rate Limits
  slug: assurant-rate-limits
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Assurant API Rules
  rule_count: 56
  severity_counts:
    error: 54
    hint: 0
    info: 1
    warn: 1
  slug: assurant-rules
score:
  band: thin
  composite: 31.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.44
      facet: regulatory
      mean: 16.6
      score: 7.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 33.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.06
  coverage:
    artifact_dirs: 19
    catalog_earned: 47.5
    catalog_earned_first_party: 0.0
    catalog_gap: 67.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 13.6
    contract_quality: 54.0
    developer_ergonomics: 32.6
    discoverability: 66.1
    operational_transparency: 11.9
  previous_composite: 31.1
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 4
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 7.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/assurant/assurant-2026-06-20T172509.png
security:
- kind: authentication
  name: Assurant Authentication
  slug: assurant-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Assurant Domain Security
  slug: assurant-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: assurant
tags:
- Insurance
- Device Protection
- Embedded Insurance
- Housing
- Claims
- Fortune 500
use_cases:
- description: Mobile carriers integrate APEX APIs to offer device protection plans at point of sale and manage claims for damaged or lost devices.
  name: Mobile Carrier Device Protection
- description: Property management companies integrate the Global Housing API to offer and track renter's insurance compliance among tenants.
  name: Property Management Renters Insurance
- description: Auto dealers and F&I providers integrate Assurant's vehicle protection APIs into dealer management systems for protection product sales.
  name: Auto Dealer F&I Integration
- description: Retailers integrate APEX APIs to offer product protection programs at checkout for electronics, appliances, and other products.
  name: E-Commerce Protection Programs
website: https://www.assurant.com/
---
