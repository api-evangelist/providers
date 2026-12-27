---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: flavored
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 17.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Public API for Ausschreibungsagenten.de providing access to procurement notices and related data.
  name: Ausschreibungsagenten API
  slug: ausschreibungsagenten-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/ausschreibungsagenten-de/plans/ausschreibungsagenten-de-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ausschreibungsagenten-de-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/ausschreibungsagenten-de/llms/ausschreibungsagenten-de-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ausschreibungsagenten-de-llms.txt
- group: other
  href: https://artifacts.apis.io/ausschreibungsagenten-de/a2a/ausschreibungsagenten-de-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/ausschreibungsagenten-de-a2a.yml
- group: agent
  href: https://artifacts.apis.io/ausschreibungsagenten-de/well-known/ausschreibungsagenten-de-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ausschreibungsagenten-de-well-known.yml
- group: other
  href: https://artifacts.apis.io/ausschreibungsagenten-de/hosts/ausschreibungsagenten-de-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ausschreibungsagenten-de-hosts.yml
- group: other
  href: https://artifacts.apis.io/ausschreibungsagenten-de/vendors/ausschreibungsagenten-de-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ausschreibungsagenten-de-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.ausschreibungsagenten.de/status/ausschreibungsagenten
- group: start
  title: ''
  type: Login
  url: https://www.ausschreibungsagenten.de/login
- group: docs
  title: ''
  type: APIReference
  url: https://api.ausschreibungsagenten.de/docs
- group: auth
  href: https://artifacts.apis.io/ausschreibungsagenten-de/security/ausschreibungsagenten-de-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ausschreibungsagenten-de-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.ausschreibungsagenten.de/
- group: docs
  title: ''
  type: Documentation
  url: https://www.ausschreibungsagenten.de/docs
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.ausschreibungsagenten.de/entwickler
- group: commercial
  title: ''
  type: Pricing
  url: https://www.ausschreibungsagenten.de/pricing.md
- group: company
  title: ''
  type: About
  url: https://www.ausschreibungsagenten.de/ueber-uns
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://ausschreibungsagenten.de/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://www.ausschreibungsagenten.de/.well-known/agent-skills/index.json
coverage:
  checked: '2026-11-02'
  detail: The API documentation page renders a Swagger UI but the OpenAPI file fetched does not belong to Ausschreibungsagenten.de, indicating no usable machine‑readable spec.
  evidence:
  - status: 200
    url: https://api.ausschreibungsagenten.de/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-02'
description: Ausschreibungsagenten.de is a Berlin‑based platform that automates the discovery of public procurement notices across Germany, Austria and Switzerland. It aggregates data from dozens of official tender portals, enriches each notice with original sources, and presents searchable, explainable matches for companies to evaluate opportunities. The service emphasizes transparent AI‑driven matching, data provenance within the EU, and a user‑friendly interface for both end‑users and developers via its public API.
image: https://www.ausschreibungsagenten.de/og-image.png
layout: provider
modified: '2026-11-02'
name: Ausschreibungsagenten.de
nav: Providers
network: true
overview: 'Ausschreibungsagenten.de is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Procurement, Artificial Intelligence, Public Data, and Germany.


  Ausschreibungsagenten.de''s developer surface includes API reference, documentation, pricing, and 14 more developer resources.'
plans:
- name: Ausschreibungsagenten.de Plans Pricing
  plan_count: 5
  slug: ausschreibungsagenten-de-plans-pricing
random_paper: 14
score:
  band: emerging
  composite: 24.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.07
      facet: regulatory
      mean: 13.3
      score: 6.2
      weight: 0.15
    base: 25.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.5
  coverage:
    artifact_dirs: 12
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 31.9
    discoverability: 83.9
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 24.5
  provenance:
    conformance: unknown
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 6.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ausschreibungsagenten-de/ausschreibungsagenten-de-2026-12-08T193328.png
security:
- kind: domain-security
  name: Ausschreibungsagenten.de Domain Security
  slug: ausschreibungsagenten-de-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: ausschreibungsagenten-de
tags:
- Company
- Procurement
- Artificial Intelligence
- Public Data
- Germany
website: https://www.ausschreibungsagenten.de/
---
