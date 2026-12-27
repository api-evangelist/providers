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
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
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
  score: 3.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: beyourspace Agentic Access
  operation_count: 4
  slug: beyourspace-es-agentic-access
  summary_line: 4 operations · 4 acting
api_count: 6
apis:
- description: Normaliza definiciones JSON Schema en un manifiesto JSON de tools con nombres, descripciones y esquemas de entrada consistentes para agentes de código.
  name: Convierte JSON Schema
  slug: convierte-json-schema
- description: ''
  name: Convierte Lista Tareas
  slug: convierte-lista-tareas
- description: ''
  name: Convierte Operaciones
  slug: convierte-operaciones
- description: ''
  name: Normaliza Handoffs
  slug: normaliza-handoffs
- description: ''
  name: Normaliza Logs Uso LLM
  slug: normaliza-logs-uso-llm
- description: ''
  name: Normalize SaaS
  slug: normalize-saas
artifact_total: 9
common:
- group: agent
  href: https://artifacts.apis.io/beyourspace-es/agentic-access/beyourspace-es-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/beyourspace-es-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/beyourspace-es/rules/beyourspace-es-rules.yml
  title: ''
  type: Spectral
  url: rules/beyourspace-es-rules.yml
- group: design
  href: https://artifacts.apis.io/beyourspace-es/errors/beyourspace-es-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/beyourspace-es-problem-types.yml
- group: design
  href: https://artifacts.apis.io/beyourspace-es/conformance/beyourspace-es-conformance.yml
  title: ''
  type: Conformance
  url: conformance/beyourspace-es-conformance.yml
- group: agent
  href: https://artifacts.apis.io/beyourspace-es/llms/beyourspace-es-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/beyourspace-es-llms.txt
- group: other
  href: https://artifacts.apis.io/beyourspace-es/hosts/beyourspace-es-hosts.yml
  title: ''
  type: Hosts
  url: hosts/beyourspace-es-hosts.yml
- group: other
  href: https://artifacts.apis.io/beyourspace-es/vendors/beyourspace-es-vendors.yml
  title: ''
  type: Vendors
  url: vendors/beyourspace-es-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://beyourspace.es/privacy
- group: auth
  href: https://artifacts.apis.io/beyourspace-es/security/beyourspace-es-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/beyourspace-es-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://beyourspace.es/
- group: other
  href: https://artifacts.apis.io/beyourspace-es/privacy/beyourspace-es-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/beyourspace-es-privacy-policy.yml
created: '2026-11-02'
description: beyourspace provides a catalog of pay‑per‑use tools and APIs, automatically published and maintained by an automated system. It offers a searchable directory of APIs with usage‑based pricing, aiming to simplify discovery and integration for developers seeking ready‑to‑use services.
layout: provider
modified: '2026-11-02'
name: beyourspace
nav: Providers
network: true
overview: 'beyourspace is listed with 6 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include API Catalog, Pay-per-use, Automation, Discovery, and Spanish.


  The beyourspace catalog on APIs.io includes 1 Spectral governance ruleset.'
random_paper: 7
rules:
- authorship: generated
  effective_rule_count: 66
  extends:
  - spectral:oas
  name: beyourspace API Rules
  rule_count: 25
  severity_counts:
    error: 23
    hint: 0
    info: 1
    warn: 1
  slug: beyourspace-es-rules
score:
  band: emerging
  composite: 11.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.68
      facet: regulatory
      mean: 15.1
      score: 10.6
      weight: 0.15
    base: 12.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.57
  coverage:
    artifact_dirs: 13
    catalog_earned: 42.5
    catalog_earned_first_party: 0.0
    catalog_gap: 72.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.6
  provenance:
    agentic_access: derived
    conformance: derived
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: beyourspace Domain Security
  slug: beyourspace-es-domain-security
  summary_line: TLSv1.3 · HSTS
slug: beyourspace-es
tags:
- API Catalog
- Pay-per-use
- Automation
- Discovery
- Spanish
website: https://beyourspace.es/
---
