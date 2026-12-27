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
    auth_clarity: served
    cli: na
    consent_identity: signal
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
  score: 19.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/gringofunnels-com/llms/gringofunnels-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gringofunnels-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/gringofunnels-com/well-known/gringofunnels-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/gringofunnels-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/gringofunnels-com/hosts/gringofunnels-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gringofunnels-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/gringofunnels-com/vendors/gringofunnels-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/gringofunnels-com-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://gringofunnels.com/sign-in
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/gringofunnels
- group: auth
  href: https://artifacts.apis.io/gringofunnels-com/security/gringofunnels-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gringofunnels-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gringofunnels.com/
coverage:
  checked: '2026-11-10'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other contract files were discoverable at the API host or documentation host.
  evidence:
  - status: 0
    url: https://api.gringofunnels.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-10'
description: Monte, publique e acompanhe funis de venda com páginas, automações, leads, analytics, DTC Vault e Academy no mesmo lugar. Gringo Funnels oferece uma plataforma completa para criação de funis de vendas, permitindo personalização visual, integração de e‑mail e análise detalhada de desempenho, tudo em um único ambiente sem necessidade de plugins externos. Ideal para negócios DTC que buscam escalar suas campanhas com ferramentas de captura, nutrição e métricas avançadas.
image: https://gringofunnels.com/brand/og-gringo-funnels-v2.png
layout: provider
modified: '2026-11-10'
name: Gringo Funnels
nav: Providers
network: true
overview: Gringo Funnels is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Funnels, Analytics, Templates, Direct to Consumer, and CRM.
random_paper: 13
score:
  band: minimal
  composite: 7.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.26
      facet: regulatory
      mean: 15.1
      score: 6.7
      weight: 0.15
    base: 8.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.02
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 7.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gringofunnels-com/gringofunnels-com-2026-12-08T213330.png
security:
- kind: domain-security
  name: Gringo Funnels Domain Security
  slug: gringofunnels-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: gringofunnels-com
tags:
- Funnels
- Analytics
- Templates
- Direct to Consumer
- CRM
website: https://gringofunnels.com/
---
