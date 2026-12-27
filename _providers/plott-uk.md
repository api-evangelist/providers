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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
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
  score: 19.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Plott provides a map‑first planning search platform with an API documented on their website.
  name: Plott API
  slug: plott-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/plott-uk/plans/plott-uk-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/plott-uk-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/plott-uk/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/plott-uk/llms/plott-uk-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/plott-uk-llms.txt
- group: agent
  href: https://artifacts.apis.io/plott-uk/well-known/plott-uk-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/plott-uk-well-known.yml
- group: other
  href: https://artifacts.apis.io/plott-uk/hosts/plott-uk-hosts.yml
  title: ''
  type: Hosts
  url: hosts/plott-uk-hosts.yml
- group: other
  href: https://artifacts.apis.io/plott-uk/vendors/plott-uk-vendors.yml
  title: ''
  type: Vendors
  url: vendors/plott-uk-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://plott.uk/terms
- group: operate
  title: ''
  type: Support
  url: https://plott.uk/support
- group: operate
  title: ''
  type: StatusPage
  url: https://plott.uk/status
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://plott.uk/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://plott.uk/pricing
- group: docs
  title: ''
  type: Documentation
  url: https://dev.plott.uk/
- group: auth
  href: https://artifacts.apis.io/plott-uk/security/plott-uk-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/plott-uk-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://plott.uk/
coverage:
  checked: '2026-11-21'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract discovered on the provider's hosts.
  evidence:
  - status: 0
    url: https://api.plott.uk/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-21'
description: Plott provides a map‑first planning search platform that aggregates UK planning applications, enriches them with property and corporate data, and enables construction teams to outreach with branded letters and emails. The service covers all 337 local planning authorities, offers photorealistic 3D visualisation, continuous data refresh, and complies with UK GDPR.
image: https://plott.uk/og.png
layout: provider
modified: '2026-11-21'
name: Plott
nav: Providers
network: true
overview: 'Plott is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Planning, Real Estate, Data Enrichment, and United Kingdom.


  Plott''s developer surface includes support, pricing, documentation, and 11 more developer resources.'
plans:
- name: Plott Plans Pricing
  plan_count: 3
  slug: plott-uk-plans-pricing
random_paper: 32
score:
  band: emerging
  composite: 21.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 21.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.64
  coverage:
    artifact_dirs: 10
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 15.6
    discoverability: 64.3
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 21.6
  provenance:
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Plott Domain Security
  slug: plott-uk-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: plott-uk
tags:
- Company
- Planning
- Real Estate
- Data Enrichment
- United Kingdom
- Software-as-a-Service
website: https://plott.uk/
---
