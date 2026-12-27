---
access_model:
  confidence: low
  label: Freemium · Open access
  onboarding: open
  pricing: freemium
  public: true
  source:
  - plans
  - security
  trial: false
  try_now: true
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
  href: https://artifacts.apis.io/macalculatriceenligne-com/plans/macalculatriceenligne-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/macalculatriceenligne-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/macalculatriceenligne-com/llms/macalculatriceenligne-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/macalculatriceenligne-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/macalculatriceenligne-com/well-known/macalculatriceenligne-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/macalculatriceenligne-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/macalculatriceenligne-com/hosts/macalculatriceenligne-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/macalculatriceenligne-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/macalculatriceenligne-com/vendors/macalculatriceenligne-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/macalculatriceenligne-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://macalculatriceenligne.com/mentions-legales/
- group: commercial
  title: ''
  type: Pricing
  url: https://macalculatriceenligne.com/api-docs/pricing/
- group: docs
  title: ''
  type: Documentation
  url: https://macalculatriceenligne.com/sante/guides/
- group: auth
  href: https://artifacts.apis.io/macalculatriceenligne-com/security/macalculatriceenligne-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/macalculatriceenligne-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://macalculatriceenligne.com/
coverage:
  checked: '2026-11-17'
  detail: Documentation pages exist but no machine‑readable OpenAPI, GraphQL, AsyncAPI or other contract was found.
  evidence:
  - status: 200
    url: https://macalculatriceenligne.com/api-docs/pricing/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-17'
description: Ma Calculatrice en Ligne offers free online calculators covering taxes, salary, retirement, mileage, concrete, cable and many other domains. Users receive immediate results with detailed formulas, without registration. The service provides over 3000 calculation tools, aiming to simplify complex financial and engineering computations for French-speaking audiences.
image: https://macalculatriceenligne.com/assets/images/og-default.jpg
layout: provider
modified: '2026-11-17'
name: Ma Calculatrice en Ligne
nav: Providers
network: true
overview: 'Ma Calculatrice en Ligne is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Calculator, Finance, Engineering, French, and Free.


  Ma Calculatrice en Ligne''s developer surface includes pricing, documentation, and 8 more developer resources.'
plans:
- name: Ma Calculatrice en Ligne Plans Pricing
  plan_count: 4
  slug: macalculatriceenligne-com-plans-pricing
random_paper: 8
score:
  band: emerging
  composite: 14.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 15.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.54
  coverage:
    artifact_dirs: 10
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/macalculatriceenligne-com/macalculatriceenligne-com-2026-12-08T225651.png
security:
- kind: domain-security
  name: Ma Calculatrice en Ligne Domain Security
  slug: macalculatriceenligne-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: macalculatriceenligne-com
tags:
- Calculator
- Finance
- Engineering
- French
- Free
website: https://macalculatriceenligne.com/
---
