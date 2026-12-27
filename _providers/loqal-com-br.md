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
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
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
  score: 2.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Loqal Agentic Access
  operation_count: 7
  slug: loqal-com-br-agentic-access
  summary_line: 7 operations · 2 acting
api_count: 1
apis:
- description: API for Loqal marketplace services, enabling search and booking of local professionals.
  name: Loqal API
  slug: loqal-api
artifact_total: 5
common:
- group: agent
  href: https://artifacts.apis.io/loqal-com-br/agentic-access/loqal-com-br-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/loqal-com-br-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/loqal-com-br/rules/loqal-com-br-rules.yml
  title: ''
  type: Spectral
  url: rules/loqal-com-br-rules.yml
- group: agent
  href: https://artifacts.apis.io/loqal-com-br/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/loqal-com-br/errors/loqal-com-br-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/loqal-com-br-problem-types.yml
- group: design
  href: https://artifacts.apis.io/loqal-com-br/conformance/loqal-com-br-conformance.yml
  title: ''
  type: Conformance
  url: conformance/loqal-com-br-conformance.yml
- group: agent
  href: https://artifacts.apis.io/loqal-com-br/llms/loqal-com-br-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/loqal-com-br-llms.txt
- group: other
  href: https://artifacts.apis.io/loqal-com-br/hosts/loqal-com-br-hosts.yml
  title: ''
  type: Hosts
  url: hosts/loqal-com-br-hosts.yml
- group: other
  href: https://artifacts.apis.io/loqal-com-br/vendors/loqal-com-br-vendors.yml
  title: ''
  type: Vendors
  url: vendors/loqal-com-br-vendors.yml
- group: auth
  href: https://artifacts.apis.io/loqal-com-br/security/loqal-com-br-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/loqal-com-br-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://loqal.com.br/
- group: docs
  title: ''
  type: APIReference
  url: https://api.loqal.com.br/mcp
- group: docs
  title: ''
  type: Documentation
  url: https://loqal.com.br/para-agentes
- group: start
  title: ''
  type: GettingStarted
  url: https://loqal.com.br/seja-profissional
created: '2026-11-17'
description: Loqal is a Brazilian platform that connects users with trusted local professionals for a wide range of services, from plumbing and electrical work to cleaning, moving, and personal training. The site leverages AI assistance to match requests with vetted service providers, displaying ratings, photos, and pricing options. It operates nationwide, offering both on‑demand and scheduled services, and includes features such as location‑based search, professional profiles, and a marketplace for users to book and pay for services directly through the platform.
layout: provider
modified: '2026-11-17'
name: Loqal
nav: Providers
network: true
overview: 'Loqal is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Marketplace, Services, Brazil, Artificial Intelligence, and Home Repair.


  The Loqal catalog on APIs.io includes 1 Spectral governance ruleset.


  Loqal''s developer surface includes API reference, documentation, getting-started guide, and 10 more developer resources.'
random_paper: 38
rules:
- authorship: generated
  effective_rule_count: 67
  extends:
  - spectral:oas
  name: Loqal API Rules
  rule_count: 26
  severity_counts:
    error: 24
    hint: 0
    info: 1
    warn: 1
  slug: loqal-com-br-rules
score:
  band: emerging
  composite: 12.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.15
      facet: regulatory
      mean: 15.1
      score: 7.4
      weight: 0.15
    base: 13.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.34
  coverage:
    artifact_dirs: 14
    catalog_earned: 34.5
    catalog_earned_first_party: 0.0
    catalog_gap: 80.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 26.2
    discoverability: 60.7
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - brazil
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.3
  provenance:
    agentic_access: derived
    conformance: derived
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/loqal-com-br/loqal-com-br-2026-12-08T225524.png
security:
- kind: domain-security
  name: Loqal Domain Security
  slug: loqal-com-br-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: buscar-profissionais
  slug: loqal-com-br-buscar_profissionais
  url: https://artifacts.apis.io/loqal-com-br/skills/loqal-com-br-buscar_profissionais.md
slug: loqal-com-br
tags:
- Marketplace
- Services
- Brazil
- Artificial Intelligence
- Home Repair
website: https://loqal.com.br/
---
