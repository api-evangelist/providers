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
- description: API reference for Kariops services
  name: Kariops API
  slug: api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/kariops-com/llms/kariops-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kariops-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/kariops-com/well-known/kariops-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kariops-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/kariops-com/hosts/kariops-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kariops-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/kariops-com/vendors/kariops-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/kariops-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.kariops.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.kariops.com/privacy
- group: other
  title: ''
  type: Leadership
  url: https://www.kariops.com/ai-readiness-archetype/team/entry-point
- group: auth
  href: https://artifacts.apis.io/kariops-com/security/kariops-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kariops-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kariops.com/
coverage:
  checked: '2026-11-13'
  detail: No public API documentation or machine-readable contract was found; the API reference URL returned 404.
  evidence:
  - status: 404
    url: https://pulse.kariops.com/api
  reason: no-developer-program
  state: none
created: '2026-11-13'
description: Kariops is a Portland‑based AI Operations Architect offering fractional AI consulting and implementation services for small businesses. Founder Kari Doherty provides strategic guidance, tool selection, and end‑to‑end AI build sprints, helping clients scope projects from $5K and deliver solutions ranging $30K‑$100K. The company focuses on practical AI integration, automation, and operational efficiency for local enterprises.
layout: provider
modified: '2026-11-13'
name: kariops
nav: Providers
network: true
overview: kariops is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Consulting, Portland, and Small Business.
random_paper: 5
score:
  band: minimal
  composite: 8.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 8.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.78
  coverage:
    artifact_dirs: 9
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 53.6
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.8
  provenance:
    mcp: unknown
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
screenshot: https://apis.io/screenshots/kariops-com/kariops-com-2026-12-08T222442.png
security:
- kind: domain-security
  name: kariops Domain Security
  slug: kariops-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: kariops-com
tags:
- Artificial Intelligence
- Consulting
- Portland
- Small Business
website: https://kariops.com/
---
