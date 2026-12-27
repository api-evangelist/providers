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
- description: QualiTaTi provides AI‑powered qualitative research tools via a REST API.
  name: QualiTaTi API
  slug: qualitati-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/qualitati-com/llms/qualitati-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/qualitati-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/qualitati-com/well-known/qualitati-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/qualitati-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/qualitati-com/hosts/qualitati-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/qualitati-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/qualitati-com/vendors/qualitati-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/qualitati-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/qualitati-com/security/qualitati-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/qualitati-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://qualitati.com/
coverage:
  checked: '2026-11-22'
  detail: OpenAPI spec fetched but lacks server information to confirm ownership.
  evidence:
  - status: 200
    url: https://api.qualitati.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-22'
description: QualiTaTi is a European AI‑powered qualitative research platform offering tools for interview automation, thematic analysis, survey creation, and data annotation. It serves academic, market, and healthcare researchers with multilingual support, GDPR‑compliant data handling, and a suite of eleven specialized AI tools. The platform emphasizes affordable pricing, data privacy, and integration with popular services like Qualtrics and Claude.
layout: provider
modified: '2026-11-22'
name: QualiTaTi
nav: Providers
network: true
overview: QualiTaTi is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Qualitative Research, Artificial Intelligence, European, Academic, and Markets.
random_paper: 18
score:
  band: minimal
  composite: 4.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.68
      facet: regulatory
      mean: 18.4
      score: 7.2
      weight: 0.15
    base: 6.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.39
  coverage:
    artifact_dirs: 8
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 60.7
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 4.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 7.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: QualiTaTi Domain Security
  slug: qualitati-com-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: qualitati-com
tags:
- Qualitative Research
- Artificial Intelligence
- European
- Academic
- Markets
website: https://qualitati.com/
---
