---
access_model:
  confidence: low
  gated: partner
  gated_source:
  - tag:Partner Gated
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
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Website
  url: https://www.zensurance.com/
- group: company
  title: ''
  type: Blog
  url: https://www.zensurance.com/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://www.zensurance.com/feed
- group: company
  title: Zensurance Partnership Program
  type: Partners
  url: https://www.zensurance.com/zensurance-partnerships
- group: start
  title: Zensurance Customer Application
  type: CustomerPortal
  url: https://app.zensurance.com/
- group: build
  title: Zensurance Inc.
  type: GitHubOrganization
  url: https://github.com/zensurance
- group: company
  title: ''
  type: Careers
  url: https://www.zensurance.com/careers
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.zensurance.com/privacy-policy
- group: commercial
  title: Terms of Service
  type: TermsOfService
  url: https://www.zensurance.com/terms-of-use
- group: operate
  title: Contact Us
  type: Support
  url: https://www.zensurance.com/contact
- group: start
  title: Get a Quote
  type: SignUp
  url: https://www.zensurance.com/quote
- group: agent
  href: https://artifacts.apis.io/zensurance/llms/zensurance-llms.txt
  title: Zensurance llms.txt
  type: LLMsTxt
  url: llms/zensurance-llms.txt
- group: auth
  href: https://artifacts.apis.io/zensurance/security/zensurance-domain-security.yml
  title: Domain and transport security posture
  type: DomainSecurity
  url: security/zensurance-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/zensurance/terms/zensurance-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/zensurance-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/zensurance/privacy/zensurance-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/zensurance-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/zensurance/eligibility/zensurance-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/zensurance-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/zensurance/data-license/zensurance-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/zensurance-data-license.yml
created: '2026-07-25'
description: Zensurance is a Toronto-based digital commercial insurance brokerage founded in 2016 that sells small-business and freelancer coverage online across every Canadian province, placing risk with Canadian carriers rather than underwriting it. Its book is commercial property and casualty — general and commercial general liability, professional liability and errors and omissions, cyber liability, directors and officers, commercial property, commercial auto, builder's risk, and a long tail of trade- and profession-specific packages — sold through a quote-to-bind web flow marketed as an instant online price with licensed broker support and claims advocacy behind it. It sits in the thin digital-broker layer beneath Canada's Big-Few carrier oligopoly, in a market with no open-insurance mandate — OSFI supervises federally-regulated insurers prudentially while FSRA, the AMF, and the other provincial regulators own market conduct, and Consumer-Driven Banking excludes insurance outright.
  Its API posture reflects that. Zensurance publishes no public, self-serve developer portal, no reference documentation, and no downloadable OpenAPI, Swagger, GraphQL, or AsyncAPI definition. The company's partnership page advertises "seamless API integrations and co-branded white-label tools" for distribution partners, but the only route to that surface is a partnership application form — the integration is partner-gated and privately negotiated. A first-party host at api.zensurance.com answers on the public internet (HTTP 200, returning a bare version string, with a /health endpoint) but it is the undocumented backend for Zensurance's own quoting and policy application, not a published product API. No ACORD, AL3, ACORD XML, NGDS, or agency-management-system integration claim appears anywhere on the company's public web properties. The one machine-addressable surface the company does publish for automated consumers is an llms.txt at www.zensurance.com/llms.txt — a 178KB marketing index
  of its pages, blog posts, and FAQs (which inadvertently lists its zenstage.wpengine.com staging host rather than the production domain). It describes insurance products for AI assistants; it documents no API.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/apis-json-logo.jpg
layout: provider
modified: '2026-07-25'
name: Zensurance
nav: Providers
network: true
overview: 'Zensurance is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Insurance, Canada, Insurtech, Brokerage, and Property and Casualty.


  Zensurance''s developer surface includes engineering blog, support, signup flow, and 14 more developer resources.'
random_paper: 6
score:
  band: emerging
  composite: 14.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.04
      facet: regulatory
      mean: 16.6
      score: 9.7
      weight: 0.15
    base: 15.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.61
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - canada
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 14.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 9.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/zensurance/zensurance-2026-09-02T171615.png
security:
- kind: domain-security
  name: Zensurance Domain Security
  slug: zensurance-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: zensurance
tags:
- Insurance
- Canada
- Insurtech
- Brokerage
- Property and Casualty
- Commercial Insurance
- Small Business Insurance
- Cyber Insurance
- Digital Brokerage
website: https://www.zensurance.com/
---
