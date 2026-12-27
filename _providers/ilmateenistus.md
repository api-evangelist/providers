---
access_model:
  confidence: low
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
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
    cli: false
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
api_count: 0
artifact_total: 3
common:
- group: other
  href: https://artifacts.apis.io/ilmateenistus/hosts/ilmateenistus-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ilmateenistus-hosts.yml
- group: other
  href: https://artifacts.apis.io/ilmateenistus/vendors/ilmateenistus-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ilmateenistus-vendors.yml
- group: auth
  href: https://artifacts.apis.io/ilmateenistus/security/ilmateenistus-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ilmateenistus-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ilmateenistus.ee/
- group: commercial
  title: ''
  type: TermsOfUse
  url: https://www.ilmateenistus.ee/meist/kasutustingimused/?lang=en
- group: operate
  title: ''
  type: Support
  url: https://www.ilmateenistus.ee/meist/kontakt/?lang=en
coverage:
  checked: '2026-10-28'
  detail: Ilmateenistus is a government weather agency that does not expose a public API.
  evidence:
  - status: 200
    url: https://www.ilmateenistus.ee/
  reason: not-a-software-company
  state: none
created: '2026-10-28'
description: Keskkonnaagentuur tagab ilmainfo ja turvatunde ning on teie jaoks olemas. Meilt saad ilmaprognoosi, vaatlusandmed 108-st seirejaamast üle Eesti. Meie ilmaradarid aitavad jälgida sajupilvede liikumist.
image: https://www.ilmateenistus.ee/wp-content/uploads/2025/06/keskkonnaagentuur_logo.png
layout: provider
modified: '2026-10-28'
name: Ilmateenistus
nav: Providers
network: true
overview: 'Ilmateenistus is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Weather, Environment, Estonia, and Government.


  Ilmateenistus'' developer surface includes support and 5 more developer resources.'
plans:
- name: Ilmateenistus Plans Pricing
  plan_count: 0
  slug: ilmateenistus-plans-pricing
random_paper: 15
score:
  band: minimal
  composite: 5.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.78
      facet: regulatory
      mean: 13.3
      score: 8.1
      weight: 0.15
    base: 6.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.79
  coverage:
    artifact_dirs: 21
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 39.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - estonia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 5.8
  provenance:
    conformance: unknown
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 8.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ilmateenistus/ilmateenistus-2026-11-03T133652.png
security:
- kind: authentication
  name: Ilmateenistus Authentication
  slug: ilmateenistus-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Ilmateenistus Domain Security
  slug: ilmateenistus-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: ilmateenistus
tags:
- Weather
- Environment
- Estonia
- Government
website: https://ilmateenistus.ee/
---
