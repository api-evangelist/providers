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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: DecisionLink provides a decision intelligence platform API for revenue modeling and optimization.
  name: DecisionLink API
  slug: decisionlink-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/decisionlink-com/well-known/decisionlink-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/decisionlink-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/decisionlink-com/hosts/decisionlink-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/decisionlink-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/decisionlink-com/vendors/decisionlink-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/decisionlink-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/decisionlink-com/security/decisionlink-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/decisionlink-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.decisionlink.com/
- group: company
  title: ''
  type: Blog
  url: https://www.xfactor.io/blog/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.xfactor.io/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.xfactor.io/privacy-policy/
- group: commercial
  href: https://artifacts.apis.io/decisionlink-com/terms/decisionlink-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/decisionlink-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/decisionlink-com/eligibility/decisionlink-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/decisionlink-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/decisionlink-com/ai-preferences/decisionlink-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/decisionlink-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/decisionlink-com/data-license/decisionlink-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/decisionlink-com-data-license.yml
created: '2026-10-25'
description: DecisionLink, now operating as XFactor, provides a decision intelligence platform that helps revenue teams simulate and optimize revenue outcomes. The platform offers tools for revenue executives, operators, and analysts to model scenarios, integrate data, and make data‑driven decisions, aiming to eliminate guesswork in revenue planning and align sales and marketing strategies.
image: https://www.xfactor.io/wp-content/uploads/2026/06/Screenshot-2026-02-02-at-11.41.10-AM-scaled-1-1024x576.png
layout: provider
modified: '2026-10-25'
name: DecisionLink
nav: Providers
network: true
overview: 'DecisionLink is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Decision Intelligence, Revenue, Simulation, and Platform.


  DecisionLink''s developer surface includes engineering blog and 11 more developer resources.'
random_paper: 0
score:
  band: emerging
  composite: 11.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 11.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.73
  coverage:
    artifact_dirs: 13
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/decisionlink-com/decisionlink-com-2026-11-03T130408.png
security:
- kind: domain-security
  name: DecisionLink Domain Security
  slug: decisionlink-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: decisionlink-com
tags:
- Company
- Decision Intelligence
- Revenue
- Simulation
- Platform
website: https://www.decisionlink.com/
---
