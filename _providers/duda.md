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
  band: agent-ready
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
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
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
  score: 29.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 9
  human_in_the_loop: 0
  name: Duda Agentic Access
  operation_count: 16
  slug: duda-agentic-access
  summary_line: 16 operations · 9 acting
api_count: 1
apis:
- baseURL: https://api.duda.co/api
  baseurl_source: declared
  description: Manage partner and customer accounts
  name: Duda Accounts API
  phrasing_intents:
  - id: accounts-create-account
    intent: Create a new account
    question: How do I create a new account for a client?
  phrasing_ops: 1
  slug: duda-accounts-api
- baseURL: https://api.duda.co/api
  baseurl_source: declared
  description: SSO and access token management
  name: Duda Authentication API
  phrasing_intents:
  - id: authentication-get-sso-link
    intent: Get a single sign-on link for an account
    question: How do I generate a link that logs a partner account into Duda automatically?
  phrasing_ops: 1
  slug: duda-authentication-api
- baseURL: https://api.duda.co/api
  baseurl_source: declared
  description: Manage site blogs and blog posts
  name: Duda Blog API
  phrasing_intents:
  - id: blog-create-blog
    intent: Create a blog on a site
    question: How do I set up a blog for a site?
  phrasing_ops: 1
  slug: duda-blog-api
- baseURL: https://api.duda.co/api
  baseurl_source: declared
  description: Manage dynamic data collections
  name: Duda Collections API
  phrasing_intents:
  - id: collections-create-collection
    intent: Create a collection on a site
    question: How do I create a new collection of items on a site?
  phrasing_ops: 1
  slug: duda-collections-api
- baseURL: https://api.duda.co/api
  baseurl_source: declared
  description: Manage eCommerce orders
  name: Duda eCommerce - Orders API
  phrasing_intents:
  - id: ecommerce-list-orders
    intent: List a site's eCommerce orders
    question: What orders have been placed on my eCommerce site?
  phrasing_ops: 1
  slug: duda-ecommerce-orders-api
- baseURL: https://api.duda.co/api
  baseurl_source: declared
  description: Manage eCommerce products
  name: Duda eCommerce - Products API
  phrasing_intents:
  - id: ecommerce-list-products
    intent: List a site's eCommerce products
    question: What products are in a site's online store?
  - id: ecommerce-create-product
    intent: Add a product to a store
    question: How do I add a new product to a site's online store?
  phrasing_ops: 2
  slug: duda-ecommerce-products-api
- baseURL: https://api.duda.co/api
  baseurl_source: declared
  description: Create and manage site pages
  name: Duda Pages API
  phrasing_intents:
  - id: pages-v2-list-pages
    intent: List a site's pages
    question: What pages exist on a site?
  - id: pages-v2-create-page
    intent: Create a page on a site
    question: How do I add a new page to a site?
  phrasing_ops: 2
  slug: duda-pages-api
- baseURL: https://api.duda.co/api
  baseurl_source: declared
  description: Create, read, update, and delete websites
  name: Duda Sites API
  phrasing_intents:
  - id: sites-create-site
    intent: Create a site from a template
    question: How do I spin up a new website from a template?
  - id: sites-get-site
    intent: Get a site's details
    question: What are the details of a particular site?
  - id: sites-delete-site
    intent: Delete a site and its data
    question: How do I permanently delete a site?
  - id: sites-list-sites
    intent: List sites in the partner account
    question: Which sites exist in my partner account?
  - id: sites-update-site
    intent: Update an existing site
    question: How do I change a site's SEO settings or alternate domains?
  phrasing_ops: 5
  slug: duda-sites-api
- baseURL: https://api.duda.co/api
  baseurl_source: declared
  description: Manage site templates
  name: Duda Templates API
  phrasing_intents:
  - id: templates-list-templates
    intent: List multi-screen templates
    question: Which multi-screen templates are available for my agency?
  phrasing_ops: 1
  slug: duda-templates-api
- baseURL: https://api.duda.co/api
  baseurl_source: declared
  description: Subscribe to site and account events
  name: Duda Webhooks API
  phrasing_intents:
  - id: create-webhook
    intent: Subscribe a URL to site or account events
    question: How do I get notified when a site or account changes?
  phrasing_ops: 1
  slug: duda-webhooks-api
artifact_total: 27
collections:
- collection_type: open
  name: Duda Partner Accounts API
  slug: open-duda-accounts-api
- collection_type: open
  name: Duda Partner Accounts Authentication API
  slug: open-duda-authentication-api
- collection_type: open
  name: Duda Partner Accounts Blog API
  slug: open-duda-blog-api
- collection_type: open
  name: Duda Partner Accounts Collections API
  slug: open-duda-collections-api
- collection_type: open
  name: Duda Partner Accounts eCommerce - Orders API
  slug: open-duda-ecommerce-orders-api
- collection_type: open
  name: Duda Partner Accounts eCommerce - Products API
  slug: open-duda-ecommerce-products-api
- collection_type: open
  name: Duda Partner Accounts Pages API
  slug: open-duda-pages-api
- collection_type: open
  name: Duda Partner Accounts Sites API
  slug: open-duda-sites-api
- collection_type: open
  name: Duda Partner Accounts Templates API
  slug: open-duda-templates-api
- collection_type: open
  name: Duda Partner Accounts Webhooks API
  slug: open-duda-webhooks-api
common:
- group: other
  href: https://artifacts.apis.io/duda/capabilities/duda-capability-edges.yml
  title: Duda Business Capability Map
  type: CapabilityMap
  url: capabilities/duda-capability-edges.yml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/DudaDev/partner-api/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/DudaDev/partner-api/releases
- group: commercial
  title: MIT
  type: License
  url: https://github.com/DudaDev/partner-api/blob/main/LICENSE
- group: agent
  href: https://artifacts.apis.io/duda/agentic-access/duda-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/duda-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/duda/security/duda-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/duda-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/duda/authentication/duda-authentication.yml
  title: ''
  type: Authentication
  url: authentication/duda-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.duda.co
- group: docs
  title: ''
  type: Documentation
  url: https://developer.duda.co
- group: build
  title: ''
  type: GitHubOrg
  url: https://github.com/dudadev
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/duda
- group: company
  title: ''
  type: Blog
  url: https://blog.duda.co/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.duda.co/pricing
- group: operate
  title: ''
  type: StatusPage
  url: https://status.duda.co
- group: other
  title: ''
  type: X
  url: https://twitter.com/buildwithduda
- group: commercial
  title: ''
  type: Plans
  url: https://raw.githubusercontent.com/api-evangelist/duda/refs/heads/main/plans/duda-plans-pricing.yml
- group: operate
  title: ''
  type: RateLimits
  url: https://raw.githubusercontent.com/api-evangelist/duda/refs/heads/main/rate-limits/duda-rate-limits.yml
- group: commercial
  title: ''
  type: FinOps
  url: https://raw.githubusercontent.com/api-evangelist/duda/refs/heads/main/finops/duda-finops.yml
created: '2026-06-13'
description: Duda is a professional website builder platform for agencies, SaaS companies, and web professionals. It provides a REST API for creating and managing websites, pages, templates, sections, content, widgets, eCommerce stores, blog posts, dynamic collections, and white-label client portal access. The platform is designed for digital agencies to build and manage websites at scale.
finops:
- has_sources: false
  method: generated
  name: Duda Finops
  primary_unit: ''
  service_category: ''
  slug: duda-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/duda.png
layout: provider
modified: '2026-06-13'
name: Duda
nav: Providers
network: true
overview: 'Duda publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Accounts API, Authentication API, Blog API, and 7 more. Tagged areas include Website Builder, Agencies, White Label, Software-as-a-Service, and E-Commerce.


  The Duda catalog on APIs.io includes 1 Spectral governance ruleset.


  Duda''s developer surface includes authentication, documentation, engineering blog, pricing, and 14 more developer resources.'
plans:
- name: Duda Plans Pricing
  plan_count: 5
  slug: duda-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 2
  name: Duda Rate Limits
  slug: duda-rate-limits
rules:
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: Duda API Rules
  rule_count: 66
  severity_counts:
    error: 59
    hint: 0
    info: 3
    warn: 4
  slug: duda-rules
score:
  band: thin
  composite: 34.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    - against: base
      contribution: -1.24
      facet: open_source
      score: 25.0
      weight: 0.1
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 37.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.67
  coverage:
    artifact_dirs: 19
    catalog_earned: 46.5
    catalog_earned_first_party: 0.0
    catalog_gap: 68.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 14.9
    contract_governance: 13.6
    contract_quality: 57.8
    developer_ergonomics: 30.2
    discoverability: 73.2
    operational_transparency: 38.1
  open_source:
    applies: true
    score: 25.0
  previous_composite: 34.7
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 10
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/duda/duda-2026-06-20T180313.png
security:
- kind: authentication
  name: Duda Authentication
  slug: duda-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Duda Domain Security
  slug: duda-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: duda
tags:
- Website Builder
- Agencies
- White Label
- Software-as-a-Service
- E-Commerce
- CMS
website: https://www.duda.co
---
