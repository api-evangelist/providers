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
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: na
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: ResíduoAPI Agentic Access
  operation_count: 8
  slug: residuoapi-com-br-agentic-access
  summary_line: 8 operations
api_count: 1
apis:
- baseURL: https://api.residuoapi.com.br
  baseurl_source: declared
  description: The Notas API from ResíduoAPI — 1 operation(s) for notas.
  name: ResíduoAPI Notas API
  slug: residuoapi-com-br-notas-api
- baseURL: https://api.residuoapi.com.br
  baseurl_source: declared
  description: The Residuos API from ResíduoAPI — 6 operation(s) for residuos.
  name: ResíduoAPI Residuos API
  slug: residuoapi-com-br-residuos-api
- baseURL: https://api.residuoapi.com.br
  baseurl_source: declared
  description: The Status API from ResíduoAPI — 1 operation(s) for status.
  name: ResíduoAPI Status API
  slug: residuoapi-com-br-status-api
artifact_total: 6
common:
- group: other
  href: https://artifacts.apis.io/residuoapi-com-br/capabilities/residuoapi-com-br-capability-edges.yml
  title: ResíduoAPI Business Capability Map
  type: CapabilityMap
  url: capabilities/residuoapi-com-br-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/residuoapi-com-br/agentic-access/residuoapi-com-br-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/residuoapi-com-br-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/residuoapi-com-br/rules/residuoapi-com-br-rules.yml
  title: ''
  type: Spectral
  url: rules/residuoapi-com-br-rules.yml
- group: design
  href: https://artifacts.apis.io/residuoapi-com-br/errors/residuoapi-com-br-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/residuoapi-com-br-problem-types.yml
- group: design
  href: https://artifacts.apis.io/residuoapi-com-br/conformance/residuoapi-com-br-conformance.yml
  title: ''
  type: Conformance
  url: conformance/residuoapi-com-br-conformance.yml
- group: other
  href: https://artifacts.apis.io/residuoapi-com-br/hosts/residuoapi-com-br-hosts.yml
  title: ''
  type: Hosts
  url: hosts/residuoapi-com-br-hosts.yml
- group: other
  href: https://artifacts.apis.io/residuoapi-com-br/vendors/residuoapi-com-br-vendors.yml
  title: ''
  type: Vendors
  url: vendors/residuoapi-com-br-vendors.yml
- group: build
  href: https://artifacts.apis.io/residuoapi-com-br/packages/residuoapi-com-br-packages.yml
  title: ''
  type: SDKs
  url: packages/residuoapi-com-br-packages.yml
- group: build
  href: https://artifacts.apis.io/residuoapi-com-br/packages/residuoapi-com-br-packages.yml
  title: ''
  type: Packages
  url: packages/residuoapi-com-br-packages.yml
- group: start
  title: ''
  type: Login
  url: https://residuoapi.com.br/login
- group: auth
  href: https://artifacts.apis.io/residuoapi-com-br/security/residuoapi-com-br-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/residuoapi-com-br-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://residuoapi.com.br/
- group: docs
  title: ''
  type: Documentation
  url: https://api-de-consulta-na-lista-de-re.readme.io/docs/getting-started
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api-de-consulta-na-lista-de-re.readme.io/docs/getting-started
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://residuoapi.com.br/privacidade
created: '2026-11-22'
description: ResíduoAPI provides a Brazilian solid waste classification lookup API sourced from IBAMA's official list. It offers searchable hierarchical data, hazard classification, and code lookup via token-authenticated endpoints. Free tier includes 5,000 requests per month, with premium plans for higher limits. The service aims to simplify integration of waste data into environmental management systems, ERP, and compliance tools, reducing manual data handling. The API is independent of IBAMA, merely exposing public data in a convenient format.
layout: provider
modified: '2026-11-22'
name: ResíduoAPI
nav: Providers
network: true
overview: 'ResíduoAPI publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Notas API, Residuos API, and Status API. Tagged areas include Company, Waste Management, Environmental, and Brazil.


  The ResíduoAPI catalog on APIs.io includes 1 Spectral governance ruleset.


  ResíduoAPI''s developer surface includes documentation and 14 more developer resources.'
random_paper: 18
rules:
- authorship: generated
  effective_rule_count: 71
  extends:
  - spectral:oas
  name: ResíduoAPI API Rules
  rule_count: 30
  severity_counts:
    error: 28
    hint: 0
    info: 1
    warn: 1
  slug: residuoapi-com-br-rules
score:
  band: emerging
  composite: 23.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.08
      facet: regulatory
      mean: 15.1
      score: 7.9
      weight: 0.15
    base: 24.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.86
  coverage:
    artifact_dirs: 15
    catalog_earned: 34.5
    catalog_earned_first_party: 0.0
    catalog_gap: 65.5
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.7
    contract_governance: 18.2
    contract_quality: 49.6
    developer_ergonomics: 16.3
    discoverability: 53.6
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
  previous_composite: 23.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 100.0
      total: 3
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: domain-security
  name: ResíduoAPI Domain Security
  slug: residuoapi-com-br-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: residuoapi-com-br
tags:
- Company
- Waste Management
- Environmental
- Brazil
website: https://residuoapi.com.br/
---
