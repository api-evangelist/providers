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
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/chegg/security/chegg-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/chegg-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/chegg/security/chegg-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/chegg-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://hackerone.com/chegg
- group: company
  title: ''
  type: Website
  url: https://www.chegg.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.chegg.com/privacypolicy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.chegg.com/termsofuse
- group: operate
  title: ''
  type: Support
  url: https://www.chegg.com/contactus
- group: company
  title: ''
  type: Blog
  url: https://www.chegg.com/press
- group: commercial
  href: https://artifacts.apis.io/chegg/terms/chegg-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/chegg-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/chegg/privacy/chegg-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/chegg-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/chegg/eligibility/chegg-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/chegg-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/chegg/ai-preferences/chegg-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/chegg-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/chegg/data-license/chegg-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/chegg-data-license.yml
created: '2026-07-17'
description: 'Chegg is an American education technology company that provides direct-to-student learning services, including 24/7 homework and expert Q&A help, step-by-step textbook solutions, practice questions, and writing, grammar, and citation tools. Founded in 2005 and headquartered in Santa Clara, California, Chegg began as a textbook-rental marketplace and expanded into a subscription study-support platform (Chegg Study, Chegg Writing, Chegg Math Solver) plus tutoring and skills offerings. Chegg operates as a consumer web/mobile product rather than a developer platform: it exposes no public developer portal, published API, or SDKs at this time. Its public technical surface is limited to a coordinated vulnerability disclosure program on HackerOne and standard web security/policy pages. Surfaced as a portfolio company of Kleiner Perkins and enriched by the API Evangelist pipeline.'
image: https://www.chegg.com/favicon.ico
layout: provider
modified: '2026-07-18'
name: Chegg
nav: Providers
network: true
overview: 'Chegg is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Education, EdTech, and Learning.


  Chegg''s developer surface includes support, engineering blog, and 11 more developer resources.'
random_paper: 30
score:
  band: emerging
  composite: 14.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.53
      facet: regulatory
      mean: 18.4
      score: 21.9
      weight: 0.15
    base: 13.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.36
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 14.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 21.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/chegg/chegg-2026-10-11T184228.png
security:
- kind: domain-security
  name: Chegg Domain Security
  slug: chegg-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Chegg Vulnerability Disclosure
  slug: chegg-vulnerability-disclosure
  summary_line: Hackerone
slug: chegg
tags:
- Company
- Consumer
- Education
- EdTech
- Learning
- Students
- Homework Help
- Textbooks
website: https://www.chegg.com
---
