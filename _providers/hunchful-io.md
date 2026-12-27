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
- description: Family‑focused calendar and list‑making platform API
  name: Hunchful API
  slug: hunchful-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/hunchful-io/llms/hunchful-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hunchful-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/hunchful-io/well-known/hunchful-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hunchful-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/hunchful-io/hosts/hunchful-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hunchful-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/hunchful-io/vendors/hunchful-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hunchful-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/hunchful-io/security/hunchful-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hunchful-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hunchful.io/
coverage:
  checked: '2026-11-12'
  detail: API reference page https://hunchful.io/api returns HTML with no OpenAPI or other machine‑readable contract.
  evidence:
  - status: 200
    url: https://hunchful.io/api
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-11'
description: Hunchful provides a family‑focused calendar and list‑making platform that integrates AI assistance. Users can add tasks like “tyre change Saturday 10” and have them appear in their weekly view, share lists and dinners with family members, and benefit from an AI that helps without serving ads. The service emphasizes portable, revisable AI models that users own, aiming to keep personal data under user control.
image: https://hunchful.io/og-home.png
layout: provider
modified: '2026-11-11'
name: Hunchful
nav: Providers
network: true
overview: Hunchful is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Family, Calendar, Artificial Intelligence, Productivity, and Sweden.
random_paper: 2
score:
  band: minimal
  composite: 5.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.18
      facet: regulatory
      mean: 15.1
      score: 7.2
      weight: 0.15
    base: 6.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.25
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 64.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - sweden
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - nordics
  previous_composite: 5.2
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hunchful-io/hunchful-io-2026-12-08T215439.png
security:
- kind: domain-security
  name: Hunchful Domain Security
  slug: hunchful-io-domain-security
  summary_line: TLSv1.3 · HSTS
slug: hunchful-io
tags:
- Family
- Calendar
- Artificial Intelligence
- Productivity
- Sweden
website: https://hunchful.io/
---
