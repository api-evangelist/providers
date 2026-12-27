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
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/imerso/security/imerso-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/imerso-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/imerso/plans/imerso-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/imerso-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://imerso.com
- group: other
  title: ''
  type: Product
  url: https://www.imerso.com/product
- group: commercial
  title: ''
  type: Pricing
  url: https://www.imerso.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.imerso.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.imerso.com/contact-us
- group: start
  title: ''
  type: SignUp
  url: https://app.imerso.com/
- group: start
  title: ''
  type: Login
  url: https://app.imerso.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.imerso.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.imerso.com/privacy-policy
- group: other
  title: ''
  type: CaseStudies
  url: https://www.imerso.com/case-studies
- group: commercial
  href: https://artifacts.apis.io/imerso/terms/imerso-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/imerso-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/imerso/privacy/imerso-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/imerso-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/imerso/eligibility/imerso-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/imerso-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/imerso/ai-preferences/imerso-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/imerso-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/imerso/data-license/imerso-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/imerso-data-license.yml
created: '2026-07-17'
description: Imerso is a construction management and quality-control software company that connects the onsite as-built reality to BIM models. Using 3D laser scanning (including a free Imerso Capture mobile app for Leica BLK360 scanners) and in-house AI models, its Site Checker automatically compares the built status of a jobsite against BIM plan specifications, surfacing deviations, progress tracking, and as-built data grouped by traffic-light categories. The platform targets general contractors and BIM teams for automated site supervision, progress reporting, and issue detection, and promotes 100% open data with direct integrations into tools such as Autodesk Construction Cloud. Imerso is a 500 Global portfolio company. No public developer API, SDK, or documentation surface has been found; this profile is maintained as a company record.
image: https://www.imerso.com/hubfs/HomeImerso2.png
layout: provider
modified: '2026-07-19'
name: Imerso
nav: Providers
network: true
overview: 'Imerso is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Construction, BIM, Reality Capture, and 3D Scanning.


  Imerso''s developer surface includes pricing, engineering blog, support, signup flow, and 13 more developer resources.'
plans:
- name: Imerso Plans Pricing
  plan_count: 1
  slug: imerso-plans-pricing
random_paper: 15
score:
  band: emerging
  composite: 15.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.61
      facet: regulatory
      mean: 15.1
      score: 11.0
      weight: 0.15
    base: 16.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.39
  coverage:
    artifact_dirs: 12
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 15.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/imerso/imerso-2026-07-25T222124.png
security:
- kind: domain-security
  name: Imerso Domain Security
  slug: imerso-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: imerso
tags:
- Company
- Construction
- BIM
- Reality Capture
- 3D Scanning
- Digital Twin
- Quality Control
- Artificial Intelligence
website: https://imerso.com
---
