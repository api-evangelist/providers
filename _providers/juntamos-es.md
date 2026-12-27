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
api_count: 1
apis:
- description: Juntamos provides tools for group activities such as secret Santa draws, polls, shared expenses, and scheduling via a public web interface.
  name: Juntamos API
  slug: api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/juntamos-es/llms/juntamos-es-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/juntamos-es-llms.txt
- group: other
  href: https://artifacts.apis.io/juntamos-es/hosts/juntamos-es-hosts.yml
  title: ''
  type: Hosts
  url: hosts/juntamos-es-hosts.yml
- group: auth
  href: https://artifacts.apis.io/juntamos-es/security/juntamos-es-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/juntamos-es-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://juntamos.es/
- group: company
  title: ''
  type: About
  url: https://juntamos.es/sobre-nosotros
- group: operate
  title: ''
  type: Contact
  url: https://juntamos.es/contacto
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://juntamos.es/privacidad
- group: commercial
  title: ''
  type: TermsOfService
  url: https://juntamos.es/aviso-legal
coverage:
  checked: '2026-11-13'
  detail: Provider only offers an MCP endpoint and no public OpenAPI/GraphQL/AsyncAPI spec discovered.
  evidence:
  - status: 405
    url: https://juntamos.es/mcp
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-13'
description: Juntamos is an independent Spanish project that provides tools for group activities such as secret Santa draws, polls, shared expenses, and scheduling. Users can create events without registering, with data automatically deleted after 90 days. The service is funded by Google ads and voluntary tips, and it sources public data transparently. It aims to simplify group coordination while respecting privacy.
layout: provider
modified: '2026-11-13'
name: Juntamos
nav: Providers
network: true
overview: Juntamos is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Collaboration, Tools, Privacy, and Spanish.
random_paper: 22
score:
  band: minimal
  composite: 8.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 9.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.65
  coverage:
    artifact_dirs: 8
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 60.7
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - spain
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 8.6
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/juntamos-es/juntamos-es-2026-12-08T222134.png
security:
- kind: domain-security
  name: Juntamos Domain Security
  slug: juntamos-es-domain-security
  summary_line: TLSv1.3 · HSTS
slug: juntamos-es
tags:
- Company
- Collaboration
- Tools
- Privacy
- Spanish
website: https://juntamos.es/
---
