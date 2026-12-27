---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
api_count: 1
apis:
- description: RESTful Data API over BuildZoom's Building Permit Database — property permit history and contractor license/permit information, with batch requests and sub-second latency. Delivered as part of the bui
  name: BuildZoom Data API
  slug: buildzoom-data-api
artifact_total: 2
common:
- group: design
  href: https://artifacts.apis.io/buildzoom/conformance/buildzoom-conformance.yml
  title: ''
  type: Conformance
  url: conformance/buildzoom-conformance.yml
- group: other
  href: https://artifacts.apis.io/buildzoom/hosts/buildzoom-hosts.yml
  title: ''
  type: Hosts
  url: hosts/buildzoom-hosts.yml
- group: build
  href: https://artifacts.apis.io/buildzoom/integrations/buildzoom-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/buildzoom-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/buildzoom/vendors/buildzoom-vendors.yml
  title: ''
  type: Vendors
  url: vendors/buildzoom-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.buildzoom.com/press
- group: other
  title: ''
  type: Leadership
  url: https://www.buildzoom.com/team
- group: auth
  href: https://artifacts.apis.io/buildzoom/security/buildzoom-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/buildzoom-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.buildzoom.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.buildzoomdata.com/
- group: company
  title: ''
  type: Blog
  url: https://www.buildzoom.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.buildzoom.com/subscriptions
- group: start
  title: ''
  type: Login
  url: https://www.buildzoomdata.com/user/sign_in
- group: operate
  title: ''
  type: Support
  url: https://www.buildzoom.com/help
- group: operate
  title: ''
  type: HelpCenter
  url: https://www.buildzoom.com/contact-us
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/buildzoom
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.buildzoomdata.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.buildzoomdata.com/privacy-policy
- group: docs
  title: ''
  type: Documentation
  url: https://www.buildzoomdata.com/
- group: docs
  title: ''
  type: APIReference
  url: https://www.buildzoomdata.com/
- group: commercial
  href: https://artifacts.apis.io/buildzoom/terms/buildzoom-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/buildzoom-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/buildzoom/privacy/buildzoom-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/buildzoom-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/buildzoom/eligibility/buildzoom-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/buildzoom-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/buildzoom/ai-preferences/buildzoom-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/buildzoom-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/buildzoom/data-license/buildzoom-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/buildzoom-data-license.yml
coverage:
  checked: '2026-12-12'
  detail: API documentation page renders via JavaScript and provides no machine‑readable OpenAPI/GraphQL spec.
  evidence:
  - status: 404
    url: https://www.buildzoom.com/graphql
  - status: 404
    url: https://api.buildzoomdata.com/openapi.json
  reason: js-rendered-docs
  state: unreadable
created: '2026-07-17'
description: BuildZoom connects homeowners and property owners with vetted local general contractors, using data-driven matching across profiles for 4M+ licensed contractors and construction-permit history spanning hundreds of millions of projects. Alongside the contractor marketplace, BuildZoom operates the Building Permit Database (buildzoomdata.com) — a normalized dataset of 350M+ building permits covering 25+ years, 2,400 jurisdictions, and 90% of the US population, plus 6M+ licensed contractors. That data is delivered through bulk data exports (weekly/monthly, full and incremental), a RESTful Data API with batch requests and sub-second latency for property permit history and contractor license/permit lookups, a Data Explorer web app, and a Permit Map. BuildZoom is backed by Andreessen Horowitz (a16z) and Y Combinator.
image: https://media.buildzoom.com/filestack/image/wqbUmQhIT6SVewUC4qcK
layout: provider
modified: '2026-07-18'
name: BuildZoom
nav: Providers
network: true
overview: 'BuildZoom is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Construction, Building Permits, Contractors, and Real Estate.


  BuildZoom''s developer surface includes engineering blog, pricing, support, documentation, API reference, and 19 more developer resources.'
random_paper: 21
score:
  band: emerging
  composite: 20.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.15
      facet: regulatory
      mean: 15.1
      score: 7.4
      weight: 0.15
    base: 21.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.47
  coverage:
    artifact_dirs: 22
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 32.6
    discoverability: 76.8
    operational_transparency: 4.8
  previous_composite: 20.4
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/buildzoom/buildzoom-2026-07-25T204054.png
security:
- kind: domain-security
  name: BuildZoom Domain Security
  slug: buildzoom-domain-security
  summary_line: TLSv1.3 · DMARC
slug: buildzoom
tags:
- Company
- Construction
- Building Permits
- Contractors
- Real Estate
- Home Improvement
- Property Data
- Marketplace
website: https://www.buildzoom.com/
---
