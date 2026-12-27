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
  score: 18.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Public REST API providing access to French legal texts and jurisprudence.
  name: Justicelibre API
  slug: api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/justicelibre-org/llms/justicelibre-org-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/justicelibre-org-llms.txt
- group: agent
  href: https://artifacts.apis.io/justicelibre-org/well-known/justicelibre-org-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/justicelibre-org-well-known.yml
- group: other
  href: https://artifacts.apis.io/justicelibre-org/hosts/justicelibre-org-hosts.yml
  title: ''
  type: Hosts
  url: hosts/justicelibre-org-hosts.yml
- group: other
  href: https://artifacts.apis.io/justicelibre-org/vendors/justicelibre-org-vendors.yml
  title: ''
  type: Vendors
  url: vendors/justicelibre-org-vendors.yml
- group: auth
  href: https://artifacts.apis.io/justicelibre-org/security/justicelibre-org-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/justicelibre-org-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://justicelibre.org/
coverage:
  checked: '2026-11-13'
  detail: API documentation at https://justicelibre.org/api/ provides endpoint list but no machine‑readable OpenAPI/GraphQL spec.
  evidence:
  - status: 200
    url: https://justicelibre.org/api/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-13'
description: Justicelibre is a French non-profit association providing free, programmatic access to French legal texts and jurisprudence. It aggregates open data from official sources such as the Cour de cassation, Conseil d'État, Légifrance, CEDH, and CJUE, offering an MCP endpoint for AI models like Claude and ChatGPT. The service is open-source, MIT‑licensed, and hosted on Hetzner, aiming to democratize legal information without registration.
image: https://justicelibre.org/logo.svg
layout: provider
modified: '2026-11-13'
name: Justicelibre
nav: Providers
network: true
overview: Justicelibre is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Legal Tech, Open Data, Non-Profit, French Law, and Artificial Intelligence.
random_paper: 18
score:
  band: minimal
  composite: 6.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.75
      facet: regulatory
      mean: 13.3
      score: 8.3
      weight: 0.15
    base: 7.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.57
  coverage:
    artifact_dirs: 8
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 73.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 6.6
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 8.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/justicelibre-org/justicelibre-org-2026-12-08T222231.png
security:
- kind: domain-security
  name: Justicelibre Domain Security
  slug: justicelibre-org-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: justicelibre-org
tags:
- Legal Tech
- Open Data
- Non-Profit
- French Law
- Artificial Intelligence
website: https://justicelibre.org/
---
