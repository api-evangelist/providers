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
  href: https://artifacts.apis.io/giornaledellepmi-it/security/giornaledellepmi-it-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/giornaledellepmi-it-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/giornaledellepmi-it/llms/giornaledellepmi-it-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/giornaledellepmi-it-llms.txt
- group: other
  href: https://artifacts.apis.io/giornaledellepmi-it/hosts/giornaledellepmi-it-hosts.yml
  title: ''
  type: Hosts
  url: hosts/giornaledellepmi-it-hosts.yml
- group: other
  href: https://artifacts.apis.io/giornaledellepmi-it/vendors/giornaledellepmi-it-vendors.yml
  title: ''
  type: Vendors
  url: vendors/giornaledellepmi-it-vendors.yml
- group: auth
  href: https://artifacts.apis.io/giornaledellepmi-it/security/giornaledellepmi-it-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/giornaledellepmi-it-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/giornaledellepmi-it/security/giornaledellepmi-it-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/giornaledellepmi-it-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://giornaledellepmi.it/
- group: start
  title: ''
  type: GettingStarted
  url: https://giornaledellepmi.it/chi-siamo/
- group: company
  title: ''
  type: Blog
  url: https://giornaledellepmi.it/category/comunicati-stampa/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://giornaledellepmi.it/privacy-policy/
created: '2026-11-10'
description: 'Il Giornale delle PMI è un magazine online per chi guida o lavora in una piccola e media impresa italiana: imprenditori, manager, professionisti. Pubblicato dal 2013, aggiorna il sito quotidianamente e offre notizie su fisco, finanziamenti, lavoro, export, tecnologia e intelligenza artificiale, con oltre 400 autori e 4.500 iscritti alla newsletter.'
image: https://giornaledellepmi.it/wp-content/uploads/2015/12/logo.png
layout: provider
modified: '2026-11-10'
name: Il Giornale delle PMI
nav: Providers
network: true
overview: 'Il Giornale delle PMI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Magazine, Media, Italian, Small Business, and Business.


  Il Giornale delle PMI''s developer surface includes getting-started guide, engineering blog, and 8 more developer resources.'
random_paper: 39
score:
  band: emerging
  composite: 11.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.12
      facet: regulatory
      mean: 15.1
      score: 15.9
      weight: 0.15
    base: 11.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.4
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 55.4
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.4
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Il Giornale delle PMI Domain Security
  slug: giornaledellepmi-it-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Il Giornale delle PMI Vulnerability Disclosure
  slug: giornaledellepmi-it-vulnerability-disclosure
  summary_line: no policy recorded
slug: giornaledellepmi-it
tags:
- Magazine
- Media
- Italian
- Small Business
- Business
website: https://giornaledellepmi.it/
---
