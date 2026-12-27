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
  score: 10.6
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/inera/well-known/inera-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/inera-well-known.yml
- group: other
  href: https://artifacts.apis.io/inera/hosts/inera-hosts.yml
  title: ''
  type: Hosts
  url: hosts/inera-hosts.yml
- group: auth
  href: https://artifacts.apis.io/inera/security/inera-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/inera-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.inera.se/
- group: company
  title: ''
  type: Blog
  url: https://www.inera.se/aktuellt/
- group: operate
  title: ''
  type: Support
  url: https://www.inera.se/kontakta-oss/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 401
    url: https://kundportal.inera.se/api/mcp
  - status: 200
    url: https://www.inera.se/
  reason: no-developer-program
  state: none
created: '2026-10-12'
description: Inera is a Swedish digitalization company that works on behalf of municipalities and regions to develop and maintain digital services for the welfare sector. It provides platforms such as 1177 Vårdguiden, NLL (National Patient Overview), and various digital portals for citizens, healthcare professionals, and public administrations. Inera focuses on secure, interoperable, and user‑centric solutions that enable access to health information, appointment booking, and other public services through modern web and mobile applications.
layout: provider
modified: '2026-10-12'
name: Inera
nav: Providers
network: true
overview: 'Inera is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Digital Health, Sweden, Public Sector, and Healthcare.


  Inera''s developer surface includes engineering blog, support, and 4 more developer resources.'
random_paper: 7
score:
  band: minimal
  composite: 5.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.6
      facet: regulatory
      mean: 12.1
      score: 8.1
      weight: 0.15
    base: 5.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.26
  coverage:
    artifact_dirs: 8
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 44.6
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - sweden
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - nordics
  previous_composite: 5.3
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/inera/inera-2026-11-03T133745.png
security:
- kind: domain-security
  name: Inera Domain Security
  slug: inera-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: inera
tags:
- Company
- Digital Health
- Sweden
- Public Sector
- Healthcare
website: https://www.inera.se/
---
