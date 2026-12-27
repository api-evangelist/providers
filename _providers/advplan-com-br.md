---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 40.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 17
  human_in_the_loop: 0
  name: AdvPlan Agentic Access
  operation_count: 30
  slug: advplan-com-br-agentic-access
  summary_line: 30 operations · 17 acting
api_count: 1
apis:
- baseURL: https://lp.advplan.com.br
  baseurl_source: declared
  description: Processos e casos, com linha do tempo e fases
  name: AdvPlan Casos API
  slug: advplan-com-br-casos-api
- baseURL: https://lp.advplan.com.br
  baseurl_source: declared
  description: Cadastro de clientes do escritório
  name: AdvPlan Clientes API
  slug: advplan-com-br-clientes-api
- baseURL: https://lp.advplan.com.br
  baseurl_source: declared
  description: Honorários e despesas
  name: AdvPlan Cobranças API
  slug: advplan-com-br-cobran-as-api
- baseURL: https://lp.advplan.com.br
  baseurl_source: declared
  description: Documentos do caso e geração a partir de modelos
  name: AdvPlan Documentos API
  slug: advplan-com-br-documentos-api
- baseURL: https://lp.advplan.com.br
  baseurl_source: declared
  description: Prazos processuais. Criar prazo pela API NÃO dispensa a aprovação humana no painel.
  name: AdvPlan Prazos API
  slug: advplan-com-br-prazos-api
artifact_total: 11
common:
- group: other
  href: https://artifacts.apis.io/advplan-com-br/capabilities/advplan-com-br-capability-edges.yml
  title: AdvPlan Business Capability Map
  type: CapabilityMap
  url: capabilities/advplan-com-br-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/advplan-com-br/agentic-access/advplan-com-br-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/advplan-com-br-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/advplan-com-br/rules/advplan-com-br-rules.yml
  title: ''
  type: Spectral
  url: rules/advplan-com-br-rules.yml
- group: design
  href: https://artifacts.apis.io/advplan-com-br/vocabulary/advplan-com-br-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/advplan-com-br-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/advplan-com-br/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/advplan-com-br/errors/advplan-com-br-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/advplan-com-br-problem-types.yml
- group: design
  href: https://artifacts.apis.io/advplan-com-br/conformance/advplan-com-br-conformance.yml
  title: ''
  type: Conformance
  url: conformance/advplan-com-br-conformance.yml
- group: agent
  href: https://artifacts.apis.io/advplan-com-br/llms/advplan-com-br-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/advplan-com-br-llms.txt
- group: agent
  href: https://artifacts.apis.io/advplan-com-br/well-known/advplan-com-br-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/advplan-com-br-well-known.yml
- group: other
  href: https://artifacts.apis.io/advplan-com-br/hosts/advplan-com-br-hosts.yml
  title: ''
  type: Hosts
  url: hosts/advplan-com-br-hosts.yml
- group: other
  href: https://artifacts.apis.io/advplan-com-br/vendors/advplan-com-br-vendors.yml
  title: ''
  type: Vendors
  url: vendors/advplan-com-br-vendors.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.advplan.com.br/
- group: auth
  href: https://artifacts.apis.io/advplan-com-br/security/advplan-com-br-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/advplan-com-br-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://advplan.com.br/
- group: docs
  title: ''
  type: Documentation
  url: https://advplan.com.br/docs
- group: docs
  title: ''
  type: APIReference
  url: https://advplan.com.br/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://advplan.com.br/cadastro
- group: operate
  title: ''
  type: Support
  url: mailto:contato@advplan.com.br
- group: commercial
  title: ''
  type: Pricing
  url: https://advplan.com.br/quanto-custa-software-juridico
- group: start
  title: ''
  type: SignUp
  url: https://advplan.com.br/cadastro
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://app.advplan.com.br/mcp
  - status: 200
    url: https://advplan.com.br/
  reason: partner-login
  state: gated
created: '2026-10-31'
description: AdvPlan is a Brazilian legal‑tech platform that uses artificial intelligence to assist lawyers in managing cases, deadlines, documents, finances and client communications. The system reads publications from the DJEN (Diário de Justiça Eletrônico Nacional), automatically calculates deadlines accounting for holidays and suspensions, and presents suggested actions for attorney approval. It integrates WhatsApp, calendar sync, and offers a free 14‑day trial without requiring a credit card. AdvPlan aims to reduce operational risk for law firms by centralising workflow in a single web‑based interface.
image: https://advplan.com.br/images/advplan/og-image.png
layout: provider
modified: '2026-10-31'
name: AdvPlan
nav: Providers
network: true
overview: 'AdvPlan publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Casos API, Clientes API, Cobranças API, and 2 more. Tagged areas include Legal Tech, Artificial Intelligence, Software, Brazil, and Law Practice.


  The AdvPlan catalog on APIs.io includes 1 Spectral governance ruleset.


  AdvPlan''s developer surface includes documentation, API reference, getting-started guide, support, pricing, signup flow, and 14 more developer resources.'
random_paper: 3
rules:
- authorship: generated
  effective_rule_count: 54
  extends:
  - spectral:oas
  name: AdvPlan API Rules
  rule_count: 13
  severity_counts:
    error: 11
    hint: 0
    info: 1
    warn: 1
  slug: advplan-com-br-rules
score:
  band: thin
  composite: 35.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.69
      facet: regulatory
      mean: 15.1
      score: 10.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 37.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.83
  coverage:
    artifact_dirs: 25
    catalog_earned: 42.8
    catalog_earned_first_party: 0.0
    catalog_gap: 72.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 22.0
    contract_quality: 55.3
    developer_ergonomics: 48.1
    discoverability: 73.2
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
  previous_composite: 35.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/advplan-com-br/advplan-com-br-2026-12-08T091314.png
security:
- kind: authentication
  name: AdvPlan Authentication
  slug: advplan-com-br-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: AdvPlan Domain Security
  slug: advplan-com-br-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: create-case
  slug: advplan-com-br-create-case
  url: https://artifacts.apis.io/advplan-com-br/skills/advplan-com-br-create-case.md
- name: list-cases
  slug: advplan-com-br-list-cases
  url: https://artifacts.apis.io/advplan-com-br/skills/advplan-com-br-list-cases.md
slug: advplan-com-br
tags:
- Legal Tech
- Artificial Intelligence
- Software
- Brazil
- Law Practice
website: https://advplan.com.br/
---
