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
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/rezonant/security/rezonant-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rezonant-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.rezonant.app
- group: docs
  title: ''
  type: Documentation
  url: https://help.rezonant.app/
- group: start
  title: ''
  type: GettingStarted
  url: https://help.rezonant.app/getting-started/create-your-first-chat
- group: operate
  title: ''
  type: Support
  url: https://help.rezonant.app/
- group: company
  title: ''
  type: Blog
  url: https://www.rezonant.app/content/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.rezonant.app/content/pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.rezonant.app/signup
- group: start
  title: ''
  type: Login
  url: https://www.rezonant.app/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.rezonant.app/content/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.rezonant.app/content/privacy
- group: commercial
  href: https://artifacts.apis.io/rezonant/terms/rezonant-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/rezonant-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/rezonant/privacy/rezonant-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/rezonant-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/rezonant/eligibility/rezonant-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/rezonant-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/rezonant/ai-preferences/rezonant-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/rezonant-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/rezonant/data-license/rezonant-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/rezonant-data-license.yml
created: '2026-07-17'
description: Rezonant is a London-based product development workspace, founded by former Stripe UK engineering leader Emma Burrows, that captures product intent and carries it all the way through tasks, coding agents, and shipped code. It helps product managers and engineering teams turn product vision into engineering-ready work by connecting to their existing stack (Jira, Linear, GitHub, and docs), shaping intent into buildable tasks, and delivering code while keeping teams in control. Rezonant exited stealth in 2026 with $6M in seed funding from General Catalyst and firstminute Capital. It is offered as a credit-metered SaaS with Free, Business, and Enterprise (SSO/SCIM) plans plus a Chrome extension. This API Evangelist profile was surfaced from the General Catalyst portfolio; the company publishes a product help center but no public developer API at this time.
image: https://rezonant.app/rezonant-logo-opengraph.png
layout: provider
modified: '2026-07-21'
name: Rezonant
nav: Providers
network: true
overview: 'Rezonant is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Product Management, Software Development, AI Agents, and Developer Tools.


  Rezonant''s developer surface includes documentation, getting-started guide, support, engineering blog, pricing, signup flow, and 10 more developer resources.'
random_paper: 1
score:
  band: emerging
  composite: 15.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.48
      facet: regulatory
      mean: 15.1
      score: 11.9
      weight: 0.15
    base: 16.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.68
  coverage:
    artifact_dirs: 10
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
    developer_ergonomics: 16.3
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 15.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/rezonant/rezonant-2026-09-02T153748.png
security:
- kind: domain-security
  name: Rezonant Domain Security
  slug: rezonant-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: rezonant
tags:
- Company
- Product Management
- Software Development
- AI Agents
- Developer Tools
- Engineering
- Project Management
website: https://www.rezonant.app
---
