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
    well_known_catalog: true
  schema_version: '0.2'
  score: 2.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/laserhub/security/laserhub-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/laserhub-domain-security.yml
- group: company
  title: ''
  type: BlogRSS
  url: https://laserhub.com/blog/feed/
- group: company
  title: ''
  type: Website
  url: https://laserhub.com
- group: company
  title: ''
  type: About
  url: https://laserhub.com/ueber-uns/
- group: other
  title: ''
  type: Platform
  url: https://laserhub.com/plattform/
- group: company
  title: ''
  type: Blog
  url: https://laserhub.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://laserhub.com/plattform/preise/
- group: start
  title: ''
  type: SignUp
  url: https://app.laserhub.com/register/email
- group: start
  title: ''
  type: Login
  url: https://app.laserhub.com/login
- group: operate
  title: ''
  type: Support
  url: https://laserhub.com/plattform/kundenservice/
- group: operate
  title: ''
  type: HelpCenter
  url: https://laserhub.com/plattform/faq/
- group: operate
  title: ''
  type: ContactForm
  url: https://laserhub.com/kontakt/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://laserhub.com/agb/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://laserhub.com/datenschutz/
- group: other
  title: ''
  type: Imprint
  url: https://laserhub.com/impressum/
- group: operate
  title: Laserhub Plattform Updates
  type: ChangeLog
  url: https://laserhub.com/release-notes/
- group: operate
  href: https://artifacts.apis.io/laserhub/changelog/laserhub-changelog.yml
  title: Laserhub changelog artifact
  type: ChangeLog
  url: changelog/laserhub-changelog.yml
- group: docs
  title: Konstruktions-Richtlinien (design guidelines)
  type: Guidelines
  url: https://laserhub.com/plattform/konstruktion/
- group: other
  title: Wissenswelt
  type: Knowledge
  url: https://laserhub.com/wissenswelt/
- group: company
  title: ''
  type: Press
  url: https://laserhub.com/ueber-uns/presse/
- group: company
  title: ''
  type: Careers
  url: https://laserhub.com/career/
- group: agent
  href: https://artifacts.apis.io/laserhub/llms/laserhub-llms.txt
  title: Laserhub llms.txt
  type: LLMsTxt
  url: llms/laserhub-llms.txt
- group: auth
  href: https://artifacts.apis.io/laserhub/security/laserhub-domain-security.yml
  title: Laserhub domain security probe
  type: DomainSecurity
  url: security/laserhub-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/laserhub/terms/laserhub-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/laserhub-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/laserhub/privacy/laserhub-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/laserhub-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/laserhub/eligibility/laserhub-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/laserhub-eligibility.yml
created: '2026-07-17'
description: 'Laserhub is a Stuttgart-based digital procurement platform for custom-manufactured metal and plastic parts, founded to replace the traditional RFQ cycle for sheet metal, tube and machined components with instant online quoting. Buyers register at app.laserhub.com, upload CAD files, and receive an automated feasibility check plus an instant quote covering laser cutting, plasma and flame cutting, tube laser cutting, bending, CNC turning and milling, weldments, and secondary processes such as threading, deburring, galvanising, powder coating and engraving. Laserhub is itself the contracting party and allocates each order algorithmically across a network of roughly 100 ISO 9001:2015 certified producers in Germany, Austria and Switzerland, serving both SMEs and DAX40 manufacturers with framework agreements, a parts library, sample parts, inspection certificates and design guidelines. Laserhub publishes no public developer API, SDK, or API documentation as of this profile: api.laserhub.com
  is a private AWS API Gateway that rejects unauthenticated requests, and the only machine-adjacent ordering channel the company documents is an email-based ordering flow (anfrage@laserhub.com) that its own release notes describe as still in a test phase for a subset of customers.'
image: https://laserhub.com/app/uploads/2024/01/laserhub-logo-rund.png
layout: provider
modified: '2026-10-06'
name: Laserhub
nav: Providers
network: true
overview: 'Laserhub is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Manufacturing, Metal Fabrication, Procurement, and Laser Cutting.


  Laserhub''s developer surface includes engineering blog, pricing, signup flow, support, changelog, and 21 more developer resources.'
random_paper: 14
score:
  band: emerging
  composite: 15.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 16.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.38
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 57.1
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 15.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/laserhub/laserhub-2026-07-25T224547.png
security:
- kind: domain-security
  name: Laserhub Domain Security
  slug: laserhub-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: laserhub
tags:
- Company
- Manufacturing
- Metal Fabrication
- Procurement
- Laser Cutting
- CNC Machining
- Sheet Metal
- Supply Chain
- Marketplace
- Industrial
- Germany
website: https://laserhub.com
---
