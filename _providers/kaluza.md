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
    agent_skills: documented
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
  score: 1.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for Kaluza's energy intelligence platform providing data, analytics, and integration capabilities.
  name: Kaluza Energy Platform API
  slug: kaluza-energy-platform-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/kaluza/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/kaluza/llms/kaluza-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kaluza-llms.txt
- group: other
  href: https://artifacts.apis.io/kaluza/hosts/kaluza-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kaluza-hosts.yml
- group: other
  href: https://artifacts.apis.io/kaluza/vendors/kaluza-vendors.yml
  title: ''
  type: Vendors
  url: vendors/kaluza-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.kaluza.com/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.kaluza.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.kaluza.com/newsroom
- group: other
  title: ''
  type: Leadership
  url: https://www.kaluza.com/about-us/team
- group: company
  title: ''
  type: Blog
  url: https://www.kaluza.com/blog
- group: docs
  title: ''
  type: Documentation
  url: https://developer.kaluza.com/
- group: auth
  href: https://artifacts.apis.io/kaluza/security/kaluza-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kaluza-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.kaluza.com
- group: commercial
  href: https://artifacts.apis.io/kaluza/terms/kaluza-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/kaluza-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/kaluza/privacy/kaluza-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/kaluza-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/kaluza/data-license/kaluza-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/kaluza-data-license.yml
coverage:
  checked: '2026-10-13'
  detail: Documentation pages are rendered via JavaScript, preventing machine‑readable spec discovery.
  evidence:
  - status: 200
    url: https://docs.kaluza.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-13'
description: Kaluza provides intelligent energy data management and optimisation software, helping energy retailers and suppliers to automate decision‑making, improve customer engagement, and accelerate the transition to net‑zero. Their platform offers real‑time analytics, flexible pricing, and integration capabilities across meters, market data, and customer systems, enabling smarter energy services and operational efficiency.
image: https://cdn.prod.website-files.com/68ad7ea636513871784163e4/68d3cfc0513f287f333585de_2d474dac4bd95ce02f8d039a155a6655_Kaluza%20OpenG.png
layout: provider
modified: '2026-10-13'
name: Kaluza
nav: Providers
network: true
overview: 'Kaluza is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Energy, Software, Data, Optimisation, and Retail.


  Kaluza''s developer surface includes engineering blog, documentation, and 13 more developer resources.'
random_paper: 8
score:
  band: emerging
  composite: 15.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 13.2
      score: 8.1
      weight: 0.15
    base: 15.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.15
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
    developer_ergonomics: 17.9
    discoverability: 67.9
    operational_transparency: 0.0
  previous_composite: 15.1
  provenance:
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 8.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kaluza/kaluza-2026-11-03T134304.png
security:
- kind: domain-security
  name: Kaluza Domain Security
  slug: kaluza-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: kaluza
tags:
- Energy
- Software
- Data
- Optimisation
- Retail
website: https://www.kaluza.com
---
