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
- description: Digital platform for material sample approval and compliance, documented at the developer portal.
  name: material.one API
  slug: materialone-api
artifact_total: 2
common:
- group: design
  href: https://artifacts.apis.io/material-one/conformance/material-one-conformance.yml
  title: ''
  type: Conformance
  url: conformance/material-one-conformance.yml
- group: auth
  href: https://artifacts.apis.io/material-one/well-known/material-one-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/material-one-help-security.txt
- group: agent
  href: https://artifacts.apis.io/material-one/well-known/material-one-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/material-one-well-known.yml
- group: other
  href: https://artifacts.apis.io/material-one/hosts/material-one-hosts.yml
  title: ''
  type: Hosts
  url: hosts/material-one-hosts.yml
- group: other
  href: https://artifacts.apis.io/material-one/vendors/material-one-vendors.yml
  title: ''
  type: Vendors
  url: vendors/material-one-vendors.yml
- group: auth
  href: https://artifacts.apis.io/material-one/security/material-one-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/material-one-domain-security.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://material.one/plattform
- group: docs
  title: ''
  type: Documentation
  url: https://material.one/plattform
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.material.one
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/materialone/
coverage:
  checked: '2026-11-30'
  detail: The main site renders only a JavaScript shell and the developer portal provides no machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://material.one/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-29'
description: material.one is a German-based digital platform that streamlines material sample approval, certification and compliance processes for automotive OEMs, Tier‑1 suppliers and laboratories. By digitizing test plans, evidence collection and traceability, it reduces time‑to‑market, lowers quality‑risk costs and enables secure, collaborative data exchange across the supply chain. The solution supports circular‑economy initiatives, PPWR packaging evidence and integrates with existing PLM tools, helping manufacturers achieve regulatory compliance and sustainability goals.
layout: provider
modified: '2026-11-29'
name: material.one
nav: Providers
network: true
overview: 'material.one is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Automotive, Supply Chain, Digital Platform, and Compliance.


  material.one''s developer surface includes documentation and 9 more developer resources.'
random_paper: 14
score:
  band: emerging
  composite: 14.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.24
      facet: regulatory
      mean: 15.1
      score: 13.5
      weight: 0.15
    base: 14.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.27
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
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 64.3
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.3
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/material-one/material-one-2026-12-08T230335.png
security:
- kind: domain-security
  name: material.one Domain Security
  slug: material-one-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: material-one
tags:
- Company
- Automotive
- Supply Chain
- Digital Platform
- Compliance
website: https://material.one/plattform
---
