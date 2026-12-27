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
    agent_card: conformant
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 23.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: ''
  name: Vanthal API
  slug: vanthal-api
artifact_total: 3
common:
- group: auth
  title: ''
  type: Security
  url: https://vanthal.com/seguridad/divulgacion
- group: agent
  href: https://artifacts.apis.io/vanthal-com/llms/vanthal-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vanthal-com-llms.txt
- group: other
  href: https://artifacts.apis.io/vanthal-com/a2a/vanthal-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/vanthal-com-a2a.yml
- group: auth
  href: https://artifacts.apis.io/vanthal-com/well-known/vanthal-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/vanthal-com-security.txt
- group: agent
  href: https://artifacts.apis.io/vanthal-com/well-known/vanthal-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/vanthal-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/vanthal-com/hosts/vanthal-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/vanthal-com-hosts.yml
- group: auth
  href: https://artifacts.apis.io/vanthal-com/security/vanthal-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/vanthal-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/vanthal-com/security/vanthal-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vanthal-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://vanthal.com/
coverage:
  checked: '2026-11-27'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found on the provider's hosts.
  evidence:
  - status: 404
    url: https://vanthal.com/openapi.json
  - status: 404
    url: https://api.vanthal.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-27'
description: Vanthal is an Argentine AI‑driven management platform for small and medium businesses. It custom‑builds a modular system through conversations with owners, deploying Kora – an intelligent assistant – to configure menus, areas, and modules tailored to each business, handling invoicing, tax data, and daily operations.
image: https://vanthal.com/brand/vanthal-compartir.png
layout: provider
modified: '2026-11-27'
name: Vanthal
nav: Providers
network: true
overview: Vanthal is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Management, Small Business, Argentina, and Software-as-a-Service.
random_paper: 34
score:
  band: emerging
  composite: 16.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.24
      facet: regulatory
      mean: 15.1
      score: 23.4
      weight: 0.15
    base: 15.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.59
  coverage:
    artifact_dirs: 10
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 83.9
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - argentina
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.6
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Vanthal Domain Security
  slug: vanthal-com-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Vanthal Vulnerability Disclosure
  slug: vanthal-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: vanthal-com
tags:
- Artificial Intelligence
- Management
- Small Business
- Argentina
- Software-as-a-Service
website: https://vanthal.com/
---
