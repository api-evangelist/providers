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
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 7.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Matrice del Destino Agentic Access
  operation_count: 2
  slug: matricedeldestino-it-agentic-access
  summary_line: 2 operations
api_count: 1
apis:
- description: Read-only discovery and analysis of public website content.
  name: Public Content API
  slug: public-content-api
artifact_total: 4
common:
- group: agent
  href: https://artifacts.apis.io/matricedeldestino-it/agentic-access/matricedeldestino-it-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/matricedeldestino-it-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/matricedeldestino-it/rules/matricedeldestino-it-rules.yml
  title: ''
  type: Spectral
  url: rules/matricedeldestino-it-rules.yml
- group: design
  href: https://artifacts.apis.io/matricedeldestino-it/conformance/matricedeldestino-it-conformance.yml
  title: ''
  type: Conformance
  url: conformance/matricedeldestino-it-conformance.yml
- group: agent
  href: https://artifacts.apis.io/matricedeldestino-it/llms/matricedeldestino-it-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/matricedeldestino-it-llms.txt
- group: agent
  href: https://artifacts.apis.io/matricedeldestino-it/well-known/matricedeldestino-it-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/matricedeldestino-it-well-known.yml
- group: other
  href: https://artifacts.apis.io/matricedeldestino-it/hosts/matricedeldestino-it-hosts.yml
  title: ''
  type: Hosts
  url: hosts/matricedeldestino-it-hosts.yml
- group: auth
  href: https://artifacts.apis.io/matricedeldestino-it/security/matricedeldestino-it-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/matricedeldestino-it-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://matricedeldestino.it/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://matricedeldestino.it/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://matricedeldestino.it/termini
- group: company
  title: ''
  type: Blog
  url: https://matricedeldestino.it/blog
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://matricedeldestino.it/.well-known/agent-skills/index.json
created: '2026-11-18'
description: Matrice del Destino offers a free online calculation of personal destiny matrices based on birth dates, providing detailed interpretations, books, and personalized readings. The Italian‑language site presents tools, zones, and spiritual guidance, serving thousands of users each month with astrology‑style insights and downloadable PDFs.
image: https://matricedeldestino.it/og/matrice-del-destino.jpg
layout: provider
modified: '2026-11-18'
name: Matrice del Destino
nav: Providers
network: true
overview: 'Matrice del Destino is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Astrology, Spirituality, Personal Development, and Italian.


  The Matrice del Destino catalog on APIs.io includes 1 Spectral governance ruleset.


  Matrice del Destino''s developer surface includes engineering blog and 11 more developer resources.'
random_paper: 34
rules:
- authorship: generated
  effective_rule_count: 68
  extends:
  - spectral:oas
  name: Matrice del Destino API Rules
  rule_count: 27
  severity_counts:
    error: 25
    hint: 0
    info: 1
    warn: 1
  slug: matricedeldestino-it-rules
score:
  band: emerging
  composite: 14.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 15.1
      score: 13.1
      weight: 0.15
    base: 14.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.5
  coverage:
    artifact_dirs: 15
    catalog_earned: 36.5
    catalog_earned_first_party: 0.0
    catalog_gap: 78.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 8.6
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.5
  provenance:
    agentic_access: derived
    conformance: derived
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/matricedeldestino-it/matricedeldestino-it-2026-12-08T230332.png
security:
- kind: domain-security
  name: Matrice del Destino Domain Security
  slug: matricedeldestino-it-domain-security
  summary_line: TLSv1.3 · DMARC
slug: matricedeldestino-it
tags:
- Astrology
- Spirituality
- Personal Development
- Italian
website: https://matricedeldestino.it/
---
