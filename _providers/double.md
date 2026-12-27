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
  href: https://artifacts.apis.io/double/security/double-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/double-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://withdouble.com
- group: commercial
  title: ''
  type: Pricing
  url: https://withdouble.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.withdouble.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://withdouble.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://withdouble.com/privacy
- group: operate
  title: ''
  type: Support
  url: https://withdouble.com/faq
- group: company
  title: ''
  type: Blog
  url: https://withdouble.com/blog
- group: commercial
  href: https://artifacts.apis.io/double/terms/double-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/double-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/double/privacy/double-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/double-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/double/eligibility/double-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/double-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/double/ai-preferences/double-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/double-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/double/data-license/double-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/double-data-license.yml
created: '2026-07-17'
description: Double is a New York-based future-of-work company that pairs busy executives and founders with highly vetted, US-based remote executive assistants, augmented by an AI copilot (Mingo) that helps assistants summarize tasks, draft communications, prompt follow-up questions, and report time. Founded in 2018 by the former Sunrise Calendar team (Alice Default, Christophe Lamperti, Pierre-Elie Fauche), Double delivers operations, marketing, scheduling, inbox, and administrative delegation through a managed platform and shared secure workflows built around a per-client 1Password vault. Double is not a public API provider; this API Evangelist profile tracks the company's public web properties and domain security posture.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/double.png
layout: provider
modified: '2026-07-18'
name: Double
nav: Providers
network: true
overview: 'Double is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Future Of Work, Executive Assistant, Virtual Assistant, and Productivity.


  Double''s developer surface includes pricing, signup flow, support, engineering blog, and 9 more developer resources.'
random_paper: 35
score:
  band: emerging
  composite: 12.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.41
      facet: regulatory
      mean: 17.9
      score: 8.5
      weight: 0.15
    base: 14.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.89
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
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 12.9
  provenance: null
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/double/double-2026-07-25T212320.png
security:
- kind: domain-security
  name: Double Domain Security
  slug: double-domain-security
  summary_line: TLSv1.3 · DMARC
slug: double
tags:
- Company
- Future Of Work
- Executive Assistant
- Virtual Assistant
- Productivity
- Delegation
- AI Assistant
- Remote Work
website: https://withdouble.com
---
