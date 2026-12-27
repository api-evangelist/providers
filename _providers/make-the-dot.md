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
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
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
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/make-the-dot/plans/make-the-dot-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/make-the-dot-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://www.makethedot.com
- group: commercial
  title: ''
  type: Pricing
  url: https://www.makethedot.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.makethedot.com/blog
- group: operate
  title: ''
  type: Support
  url: https://help.makethedot.com/en/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.makethedot.com/how-to-guide
- group: start
  title: ''
  type: Login
  url: https://app.makethedot.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.makethedot.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.makethedot.com/terms
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/makethedot
- group: auth
  href: https://artifacts.apis.io/make-the-dot/security/make-the-dot-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/make-the-dot-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/make-the-dot/terms/make-the-dot-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/make-the-dot-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/make-the-dot/privacy/make-the-dot-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/make-the-dot-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/make-the-dot/eligibility/make-the-dot-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/make-the-dot-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/make-the-dot/data-license/make-the-dot-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/make-the-dot-data-license.yml
created: '2026-07-17'
description: Make the Dot is an AI-powered product development platform for fashion and apparel teams. It unifies design, development, and merchandising workflows so brands can build production-ready collections digitally — reducing physical sampling, accelerating time to market, and connecting the tools teams already use (PLM, Shopify, NuOrder, Airtable, Google Suite, Salesforce, Coloro, fabric mills, and Browzwear). It serves everyone from independent Shopify brands to billion-dollar apparel companies. Make the Dot is a 500 Global portfolio company. As of this enrichment pass the company exposes a web application and a help center but publishes no public developer API, SDK, or OpenAPI surface.
image: https://cdn.prod.website-files.com/69ab2b481e7daba7def66579/6a28826601cea7215c588ce1_mtd-logo-transparent.png
layout: provider
modified: '2026-07-20'
name: Make the Dot
nav: Providers
network: true
overview: 'Make the Dot is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fashion, Apparel, Product Development, and PLM.


  Make the Dot''s developer surface includes pricing, engineering blog, support, getting-started guide, and 11 more developer resources.'
plans:
- name: Make the Dot Plans Pricing
  plan_count: 5
  slug: make-the-dot-plans-pricing
random_paper: 32
score:
  band: emerging
  composite: 23.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 24.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.3
  coverage:
    artifact_dirs: 11
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 48.2
    operational_transparency: 4.8
  previous_composite: 23.3
  provenance: null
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
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/make-the-dot/make-the-dot-2026-07-25T225934.png
security:
- kind: domain-security
  name: Make the Dot Domain Security
  slug: make-the-dot-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: make-the-dot
tags:
- Company
- Fashion
- Apparel
- Product Development
- PLM
- Design
- Merchandising
- Artificial Intelligence
- Software-as-a-Service
- Collaboration
website: https://www.makethedot.com
---
