---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
- group: other
  href: https://artifacts.apis.io/ares-intelligence/hosts/ares-intelligence-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ares-intelligence-hosts.yml
- group: auth
  href: https://artifacts.apis.io/ares-intelligence/security/ares-intelligence-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ares-intelligence-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://aresintelligence.com/
coverage:
  checked: '2026-12-09'
  detail: aresintelligence.com is a single-page JavaScript site for a Spanish-language AI and web-development services shop whose only calls to action are a contact form and contacto@aresintelligence.com; api.aresintelligence.com does not resolve and no spec, docs host, llms.txt, package or integration listing exists.
  evidence:
  - status: 200
    url: https://aresintelligence.com/
  - status: 0
    url: https://api.aresintelligence.com/
  reason: no-developer-program
  state: none
created: '2026-12-09'
description: Ares Intelligence is an artificial-intelligence and web-development services company whose Spanish-language site offers base AI algorithms adapted to each client, web and application development, data analysis, pattern and sentiment analysis, business intelligence, computer vision and custom chatbots. It appears in the Creandum portfolio (described there as helping companies find the AI opportunities inside their business) and publishes no public API, developer portal or machine-readable contract; engagement is through its contact form and contacto@aresintelligence.com.
layout: provider
modified: '2026-12-09'
name: Ares Intelligence
nav: Providers
network: true
overview: Ares Intelligence is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Business Intelligence, Machine Learning, Web Development, and Computer Vision.
plans:
- name: Ares Intelligence Plans Pricing
  plan_count: 0
  slug: ares-intelligence-plans-pricing
random_paper: 19
score:
  band: minimal
  composite: 1.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.68
      facet: regulatory
      mean: 17.9
      score: 0.0
      weight: 0.15
    base: 4.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 1.78
  coverage:
    artifact_dirs: 6
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 44.6
    operational_transparency: 0.0
  previous_composite: 1.8
  provenance: null
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 0.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Ares Intelligence Domain Security
  slug: ares-intelligence-domain-security
  summary_line: TLSv1.3
slug: ares-intelligence
tags:
- Artificial Intelligence
- Business Intelligence
- Machine Learning
- Web Development
- Computer Vision
- Chatbots
- Data Analysis
website: https://aresintelligence.com/
---
