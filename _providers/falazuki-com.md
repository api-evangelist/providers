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
    openapi_examples: partial
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 17.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 15
  human_in_the_loop: 1
  name: FalaZuki Agentic Access
  operation_count: 200
  slug: falazuki-com-agentic-access
  summary_line: 200 operations · 15 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.falazuki.com
  baseurl_source: declared
  description: Cálculos financeiros e trabalhistas.
  name: FalaZuki Calculadoras API
  slug: falazuki-com-calculadoras-api
- baseURL: https://api.falazuki.com
  baseurl_source: declared
  description: Taxas econômicas do Banco Central.
  name: FalaZuki Indicadores API
  slug: falazuki-com-indicadores-api
- baseURL: https://api.falazuki.com
  baseurl_source: declared
  description: Dados salariais do CAGED.
  name: FalaZuki Salários API
  slug: falazuki-com-sal-rios-api
- baseURL: https://api.falazuki.com
  baseurl_source: declared
  description: Health check.
  name: FalaZuki Sistema API
  slug: falazuki-com-sistema-api
- baseURL: https://api.falazuki.com
  baseurl_source: declared
  description: Tabelas publicadas com linha do tempo de vigência.
  name: FalaZuki Tabelas API
  slug: falazuki-com-tabelas-api
artifact_total: 9
common:
- group: other
  href: https://artifacts.apis.io/falazuki-com/capabilities/falazuki-com-capability-edges.yml
  title: FalaZuki Business Capability Map
  type: CapabilityMap
  url: capabilities/falazuki-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/falazuki-com/agentic-access/falazuki-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/falazuki-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/falazuki-com/rules/falazuki-com-rules.yml
  title: ''
  type: Spectral
  url: rules/falazuki-com-rules.yml
- group: design
  href: https://artifacts.apis.io/falazuki-com/vocabulary/falazuki-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/falazuki-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/falazuki-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/falazuki-com/errors/falazuki-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/falazuki-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/falazuki-com/conformance/falazuki-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/falazuki-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/falazuki-com/llms/falazuki-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/falazuki-com-llms.txt
- group: other
  href: https://artifacts.apis.io/falazuki-com/hosts/falazuki-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/falazuki-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/falazuki-com/vendors/falazuki-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/falazuki-com-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://app.falazuki.com/sign-in
- group: auth
  href: https://artifacts.apis.io/falazuki-com/security/falazuki-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/falazuki-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://falazuki.com/
created: '2026-11-07'
description: FalaZuki provides a comprehensive suite of Brazilian financial calculators and tables, offering tools for salary, taxes, investments, loans, retirement, and currency conversion. The site features up-to-date rates such as Selic, CDI, and exchange rates, and includes simulators for FGTS, unemployment insurance, and various labor calculations. It serves individuals and businesses seeking accurate financial planning resources in Portuguese.
image: https://www.falazuki.com/og-image.jpg
layout: provider
modified: '2026-11-07'
name: FalaZuki
nav: Providers
network: true
overview: 'FalaZuki publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Calculadoras API, Indicadores API, Salários API, and 2 more. Tagged areas include Finance, Calculator, Brazil, Personal Finance, and Tools.


  The FalaZuki catalog on APIs.io includes 1 Spectral governance ruleset.'
random_paper: 19
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: FalaZuki API Rules
  rule_count: 52
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 9
  slug: falazuki-com-rules
score:
  band: emerging
  composite: 21.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.41
      facet: regulatory
      mean: 15.1
      score: 5.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 24.0
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.88
  coverage:
    artifact_dirs: 16
    catalog_earned: 42.8
    catalog_earned_first_party: 0.0
    catalog_gap: 72.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 22.0
    contract_quality: 46.3
    developer_ergonomics: 1.7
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
  previous_composite: 21.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: FalaZuki Domain Security
  slug: falazuki-com-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 1
skills:
- name: falazuki-com-calculate-car-ownership-cost
  slug: falazuki-com-calculate-car-ownership-cost
  url: https://artifacts.apis.io/falazuki-com/skills/falazuki-com-calculate-car-ownership-cost.md
slug: falazuki-com
tags:
- Finance
- Calculator
- Brazil
- Personal Finance
- Tools
website: https://falazuki.com/
---
