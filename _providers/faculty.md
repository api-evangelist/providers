---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Faculty offers a Studio platform for consulting and product development. Details of the API are not publicly documented.
  name: Faculty API
  slug: faculty-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/faculty/plans/faculty-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/faculty-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/faculty/llms/faculty-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/faculty-llms.txt
- group: other
  href: https://artifacts.apis.io/faculty/hosts/faculty-hosts.yml
  title: ''
  type: Hosts
  url: hosts/faculty-hosts.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://faculty.com/pricing.md
- group: auth
  href: https://artifacts.apis.io/faculty/security/faculty-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/faculty-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://faculty.com/
- group: docs
  title: ''
  type: Documentation
  url: https://faculty.com/standards
- group: company
  title: ''
  type: About
  url: https://faculty.com/about
coverage:
  checked: '2026-12-01'
  detail: Faculty provides consulting and product development services without a public API.
  evidence:
  - status: 200
    url: https://faculty.com/
  reason: not-a-software-company
  state: none
created: '2026-12-01'
description: Faculty is a product studio based in Boulder, Colorado, focused on building standards-driven digital products and services. Founded in 2016, the company collaborates with brands like Samsung and Keybase, offering consulting, design, and development through its Studio platform. Faculty emphasizes transparent processes, best‑practice guidelines, and a commitment to quality in product development.
image: https://faculty.com/images/og/default.png
layout: provider
modified: '2026-12-01'
name: Faculty
nav: Providers
network: true
overview: 'Faculty is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Product Studio, Consulting, Design, and Development.


  Faculty''s developer surface includes pricing, documentation, and 6 more developer resources.'
plans:
- name: Faculty Plans Pricing
  plan_count: 3
  slug: faculty-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 0
  name: Faculty Rate Limits
  slug: faculty-rate-limits
score:
  band: emerging
  composite: 13.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 15.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.16
  coverage:
    artifact_dirs: 11
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 64.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 13.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Faculty Domain Security
  slug: faculty-domain-security
  summary_line: TLSv1.3 · DMARC
slug: faculty
tags:
- Company
- Product Studio
- Consulting
- Design
- Development
website: https://faculty.com/
---
