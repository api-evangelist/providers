---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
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
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 13.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Public GraphQL endpoint powering the Wuilt website/e-commerce builder. Introspection is enabled; the schema exposes read queries across sites, pages, sections, menus, forms, form submissions, plans, p
  name: Wuilt GraphQL API
  slug: wuilt-graphql-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/wuilt/plans/wuilt-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/wuilt-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/wuilt/hosts/wuilt-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/wuilt-hosts.yml
- group: build
  href: https://artifacts.apis.io/wuilt/integrations/wuilt-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/wuilt-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/wuilt/vendors/wuilt-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/wuilt-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/wuilt
- group: auth
  href: https://artifacts.apis.io/wuilt/security/wuilt-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wuilt-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://wuilt.com
- group: start
  title: ''
  type: SignUp
  url: https://app.wuilt.com/?loginAction=signup
- group: start
  title: ''
  type: Login
  url: https://app.wuilt.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://wuilt.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://wuilt.com/ar/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://wuilt.com/privacy
- group: company
  title: ''
  type: Blog
  url: https://wuilt.com/blog/
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.wuilt.com/ar/help-center
- group: operate
  title: ''
  type: Support
  url: https://wuilt.com/contact-us
- group: operate
  title: ''
  type: FAQ
  url: https://wuilt.com/faqs
- group: company
  title: ''
  type: About
  url: https://wuilt.com/about-us
- group: docs
  href: https://artifacts.apis.io/wuilt/graphql/wuilt-graphql.graphql
  title: ''
  type: GraphQL
  url: graphql/wuilt-graphql.graphql
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/wuiltapp
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/wuilt/
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/wuiltapp
- group: company
  title: ''
  type: Instagram
  url: https://www.instagram.com/wuilt_app/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/channel/UCcUPMmxpd18tj-kXYPeooRA
- group: commercial
  href: https://artifacts.apis.io/wuilt/terms/wuilt-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/wuilt-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/wuilt/privacy/wuilt-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/wuilt-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/wuilt/eligibility/wuilt-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/wuilt-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/wuilt/ai-preferences/wuilt-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/wuilt-ai-preferences.yml
coverage:
  checked: '2026-12-22'
  detail: The provider's website is a JavaScript‑rendered Webflow site with no machine‑readable API specification.
  evidence:
  - status: 200
    url: https://wuilt.com
  reason: js-rendered-docs
  state: unreadable
created: '2026-07-17'
description: Wuilt is an Egypt-based, Arabic-first no-code website and online-store builder that lets individuals and small businesses create a website, e-commerce storefront, or landing page in a few steps without prior design or development experience. The platform bundles hosting, domains, templates, a store/checkout with shipping, forms, multilingual sites, and a chat widget. Wuilt operates a public GraphQL backend at api.wuilt.com/graphql (introspection enabled) that powers its builder app, exposing read operations across sites, sections, pages, menus, forms, plans, payments, and domains. Wuilt is a portfolio company of 500 Global.
image: https://wuilt.com/favicon.ico
layout: provider
modified: '2026-07-21'
name: Wuilt
nav: Providers
network: true
overview: 'Wuilt is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Website Builder, No-Code, E-Commerce, and Hosting.


  Wuilt''s developer surface includes signup flow, pricing, engineering blog, support, FAQ, YouTube channel, and 21 more developer resources.'
plans:
- name: Wuilt Plans Pricing
  plan_count: 6
  slug: wuilt-plans-pricing
random_paper: 5
score:
  band: thin
  composite: 30.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 31.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.45
  coverage:
    artifact_dirs: 19
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 5.8
  facets:
    access_clarity: 63.8
    contract_governance: 0.0
    contract_quality: 40.2
    developer_ergonomics: 7.0
    discoverability: 66.1
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - egypt
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - africa
    - mena
    - north-africa
  previous_composite: 24.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/wuilt/wuilt-2026-09-02T171015.png
security:
- kind: domain-security
  name: Wuilt Domain Security
  slug: wuilt-domain-security
  summary_line: TLSv1.3 · DMARC
slug: wuilt
tags:
- Company
- Website Builder
- No-Code
- E-Commerce
- Hosting
- Domains
- Software-as-a-Service
- GraphQL
- Egypt
- Small Business
website: https://wuilt.com
---
