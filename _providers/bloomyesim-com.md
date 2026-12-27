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
api_count: 1
apis:
- description: API for Bloomy eSIM plans and activation
  name: Bloomy eSIM API
  slug: bloomy-esim-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/bloomyesim-com/plans/bloomyesim-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/bloomyesim-com-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/bloomyesim-com/changelog/bloomyesim-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/bloomyesim-com-changelog.yml
- group: agent
  href: https://artifacts.apis.io/bloomyesim-com/llms/bloomyesim-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bloomyesim-com-llms.txt
- group: other
  href: https://artifacts.apis.io/bloomyesim-com/hosts/bloomyesim-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bloomyesim-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://bloomyesim.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://bloomyesim.com/privacy-policy/
- group: operate
  title: ''
  type: ChangeLog
  url: https://bloomyesim.com/changelog/
- group: company
  title: ''
  type: Blog
  url: https://bloomyesim.com/blog/
- group: start
  title: ''
  type: GettingStarted
  url: https://bloomyesim.com/setup/
- group: auth
  href: https://artifacts.apis.io/bloomyesim-com/security/bloomyesim-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bloomyesim-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bloomyesim.com/
- group: commercial
  href: https://artifacts.apis.io/bloomyesim-com/terms/bloomyesim-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bloomyesim-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bloomyesim-com/privacy/bloomyesim-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bloomyesim-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/bloomyesim-com/eligibility/bloomyesim-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bloomyesim-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/bloomyesim-com/ai-preferences/bloomyesim-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/bloomyesim-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/bloomyesim-com/data-license/bloomyesim-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/bloomyesim-com-data-license.yml
created: '2026-11-02'
description: Bloomy eSIM provides a comparison platform for overseas eSIMs, offering plans across 202 countries and regions starting from ¥100. It targets students, working holiday travelers, and tourists, delivering transparent pricing, data limits, and speed information. Users can purchase and activate eSIMs with a single tap, manage usage via a personal dashboard, and receive support in Japanese. The service emphasizes clear terms, unlimited options, and easy setup for short or long stays abroad.
image: https://bloomyesim.com/wp-content/themes/swell_child/assets/images/ogp/ogp-ja-top.jpg?v=1780611432
layout: provider
modified: '2026-11-02'
name: Bloomy eSIM
nav: Providers
network: true
overview: 'Bloomy eSIM is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, eSIM, Travel, Telecommunications, and Japan.


  Bloomy eSIM''s developer surface includes changelog, engineering blog, getting-started guide, and 13 more developer resources.'
plans:
- name: Bloomy eSIM Plans Pricing
  plan_count: 19
  slug: bloomyesim-com-plans-pricing
random_paper: 12
score:
  band: emerging
  composite: 20.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.81
      facet: regulatory
      mean: 20.4
      score: 8.3
      weight: 0.15
    base: 22.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.75
  coverage:
    artifact_dirs: 16
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 64.3
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - japan
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - japan-korea
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 20.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 8.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Bloomy eSIM Domain Security
  slug: bloomyesim-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: bloomyesim-com
tags:
- Company
- eSIM
- Travel
- Telecommunications
- Japan
- Comparison
website: https://bloomyesim.com/
---
