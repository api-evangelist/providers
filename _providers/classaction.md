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
  href: https://artifacts.apis.io/classaction/security/classaction-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/classaction-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://enjin-classaction.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://enjin-classaction.com/terms/user/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://enjin-classaction.com/privacy/
- group: start
  title: ''
  type: Login
  url: https://enjin-classaction.com/login/
- group: company
  title: ''
  type: Blog
  url: https://enjin-classaction.com/column/list/
- group: commercial
  href: https://artifacts.apis.io/classaction/terms/classaction-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/classaction-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/classaction/privacy/classaction-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/classaction-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/classaction/eligibility/classaction-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/classaction-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/classaction/ai-preferences/classaction-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/classaction-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/classaction/data-license/classaction-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/classaction-data-license.yml
created: '2026-07-17'
description: ClassAction operates enjin (集団訴訟プラットフォーム enjin), a Japanese class-action / group-litigation platform that connects consumers who have suffered damages from the same party with registered attorneys to pursue collective lawsuits. Victims report their damages, registered lawyers volunteer to take on cases, and participants share legal costs and evidence so that even small-value claimants can afford to litigate. The service launched in May 2018 and is free for users. This is a consumer-facing legal-tech website with no public developer API, documentation, or SDKs; it was added to the API Evangelist network as a 500 Global portfolio lead.
image: https://enjin-classaction.com/_assets/image/favicon.ico
layout: provider
modified: '2026-07-18'
name: ClassAction
nav: Providers
network: true
overview: 'ClassAction is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Legal, Legal Tech, Class Action, and Litigation.


  ClassAction''s developer surface includes engineering blog and 10 more developer resources.'
random_paper: 12
score:
  band: emerging
  composite: 12.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 13.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.81
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - japan
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - japan-korea
  previous_composite: 12.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/classaction/classaction-2026-07-25T205517.png
security:
- kind: domain-security
  name: ClassAction Domain Security
  slug: classaction-domain-security
  summary_line: TLSv1.3
slug: classaction
tags:
- Company
- Legal
- Legal Tech
- Class Action
- Litigation
- Consumer Protection
- Japan
- Legal Services
website: https://enjin-classaction.com
---
