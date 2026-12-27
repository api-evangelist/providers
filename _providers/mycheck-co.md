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
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/mycheck-co/plans/mycheck-co-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mycheck-co-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/mycheck-co/llms/mycheck-co-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mycheck-co-llms.txt
- group: other
  href: https://artifacts.apis.io/mycheck-co/hosts/mycheck-co-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mycheck-co-hosts.yml
- group: operate
  title: ''
  type: Support
  url: https://mycheck.co/support
- group: company
  title: ''
  type: Newsroom
  url: https://mycheck.co/press
- group: start
  title: ''
  type: Login
  url: https://mycheck.co/app/login
- group: auth
  href: https://artifacts.apis.io/mycheck-co/security/mycheck-co-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mycheck-co-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mycheck.co/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mycheck.co/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mycheck.co/terms
- group: company
  title: ''
  type: Blog
  url: https://mycheck.co/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://mycheck.co/pricing
coverage:
  checked: '2026-11-18'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found on the provider's hosts.
  evidence:
  - status: 404
    url: https://mycheck.co/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-18'
description: MyCheck provides a USCIS case tracking platform that lets users monitor immigration application updates, understand what each status means, and receive next‑step checklists. Available on web, iPhone and Android, the service offers free, shareable checklists to help immigrants stay organized throughout the green‑card and visa processes.
image: https://mycheck.co/opengraph-image?bc26c1a870ba4086
layout: provider
modified: '2026-11-18'
name: MyCheck
nav: Providers
network: true
overview: 'MyCheck is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Immigration, Checklist, Mobile App, Web App, and US.


  MyCheck''s developer surface includes support, engineering blog, pricing, and 9 more developer resources.'
plans:
- name: MyCheck Plans Pricing
  plan_count: 2
  slug: mycheck-co-plans-pricing
random_paper: 35
score:
  band: emerging
  composite: 16.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 17.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.93
  coverage:
    artifact_dirs: 11
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 57.1
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: MyCheck Domain Security
  slug: mycheck-co-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: mycheck-co
tags:
- Immigration
- Checklist
- Mobile App
- Web App
- US
- USCIS
website: https://mycheck.co/
---
