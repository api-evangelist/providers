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
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: derived
    markdown_negotiation: na
    mcp_registry_listing: listed
    mcp_server: documented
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
  score: 5.2
  scored_at: '2026-12-26'
api_count: 1
artifact_total: 4
common:
- group: design
  href: https://artifacts.apis.io/vidadeaqui-es/rules/vidadeaqui-es-rules.yml
  title: ''
  type: Spectral
  url: rules/vidadeaqui-es-rules.yml
- group: design
  href: https://artifacts.apis.io/vidadeaqui-es/json-ld/vidadeaqui-es-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/vidadeaqui-es-context.jsonld
- group: design
  href: https://artifacts.apis.io/vidadeaqui-es/vocabulary/vidadeaqui-es-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/vidadeaqui-es-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/vidadeaqui-es/data-model/vidadeaqui-es-data-model.yml
  title: ''
  type: DataModel
  url: data-model/vidadeaqui-es-data-model.yml
- group: design
  href: https://artifacts.apis.io/vidadeaqui-es/conventions/vidadeaqui-es-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/vidadeaqui-es-conventions.yml
- group: design
  href: https://artifacts.apis.io/vidadeaqui-es/conventions/vidadeaqui-es-conventions.yml
  title: ''
  type: Conventions
  url: conventions/vidadeaqui-es-conventions.yml
- group: design
  href: https://artifacts.apis.io/vidadeaqui-es/errors/vidadeaqui-es-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/vidadeaqui-es-problem-types.yml
- group: design
  href: https://artifacts.apis.io/vidadeaqui-es/conformance/vidadeaqui-es-conformance.yml
  title: ''
  type: Conformance
  url: conformance/vidadeaqui-es-conformance.yml
- group: agent
  href: https://artifacts.apis.io/vidadeaqui-es/llms/vidadeaqui-es-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vidadeaqui-es-llms.txt
- group: agent
  href: https://artifacts.apis.io/vidadeaqui-es/mcp/vidadeaqui-es-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/vidadeaqui-es-mcp.yml
- group: other
  href: https://artifacts.apis.io/vidadeaqui-es/hosts/vidadeaqui-es-hosts.yml
  title: ''
  type: Hosts
  url: hosts/vidadeaqui-es-hosts.yml
- group: other
  href: https://artifacts.apis.io/vidadeaqui-es/vendors/vidadeaqui-es-vendors.yml
  title: ''
  type: Vendors
  url: vendors/vidadeaqui-es-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://vidadeaqui.es/aviso-legal
- group: auth
  href: https://artifacts.apis.io/vidadeaqui-es/security/vidadeaqui-es-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vidadeaqui-es-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://vidadeaqui.es/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://vidadeaqui.es/privacidad
coverage:
  checked: '2026-11-28'
  detail: The provider's site has no public API documentation; the /api page returns 404.
  evidence:
  - status: 404
    url: https://vidadeaqui.es/api
  reason: no-developer-program
  state: none
created: '2026-11-28'
description: Vida de aquí is a Spanish‑language health and fitness service based in Torremolinos, offering personalized workout plans, nutrition guidance, and group training sessions. The platform helps users set and achieve goals such as losing weight, gaining strength, or maintaining an active lifestyle through tailored routines and community support.
image: https://vidadeaqui.es/og.png
jsonld:
- class_count: 2
  name: Vidadeaqui Es Context
  property_count: 16
  slug: vidadeaqui-es-context
layout: provider
mcp_servers:
- description: Remote MCP server at vidadeaqui.es requiring an API key.
  name: Vida de aquí MCP Server
  slug: vidadeaqui-es-mcp-yml
modified: '2026-11-28'
name: Vida de aquí
nav: Providers
network: true
overview: 'Vida de aquí publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network. Tagged areas include Health, Fitness, Personalization, Nutrition, and Community.


  The Vida de aquí catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.'
random_paper: 34
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: Vida de aquí API Rules
  rule_count: 51
  severity_counts:
    error: 49
    hint: 0
    info: 1
    warn: 1
  slug: vidadeaqui-es-rules
score:
  band: emerging
  composite: 14.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.09
      facet: regulatory
      mean: 12.1
      score: 11.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 15.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.25
  coverage:
    artifact_dirs: 16
    catalog_earned: 40.8
    catalog_earned_first_party: 0.0
    catalog_gap: 74.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 12.7
    developer_ergonomics: 0.0
    discoverability: 58.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.2
  provenance:
    conformance: derived
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 11.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: Vida de aquí Domain Security
  slug: vidadeaqui-es-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: vidadeaqui-es
tags:
- Health
- Fitness
- Personalization
- Nutrition
- Community
website: https://vidadeaqui.es/
---
