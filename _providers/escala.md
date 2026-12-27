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
  href: https://artifacts.apis.io/escala/plans/escala-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/escala-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/escala/hosts/escala-hosts.yml
  title: ''
  type: Hosts
  url: hosts/escala-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://escala.com/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://support.escala.com/portal/es/kb
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://escala.com/privacy-policy/
- group: commercial
  title: ''
  type: Pricing
  url: https://escala.com/pricing
- group: auth
  href: https://artifacts.apis.io/escala/security/escala-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/escala-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://escala.com
coverage:
  checked: '2026-12-01'
  detail: API endpoints return 403 Forbidden without authentication
  evidence:
  - status: 403
    url: https://api.escala.com/openapi.json
  reason: auth-required
  state: gated
created: '2026-12-01'
description: Escala provides an all‑in‑one CRM platform powered by artificial intelligence, helping businesses manage contacts, automate workflows, run email and ad campaigns, and integrate WhatsApp, Facebook and Instagram messaging. The solution targets sales and insurance agents, offering tools for lead generation, policy sales, and client relationship management, with a focus on the Latin American market. It showcases case studies such as SURA Colombia and highlights high customer satisfaction scores on Google, Capterra and Trustpilot.
image: https://escala.com/wp-content/uploads/2022/08/base_logo_social.png
layout: provider
modified: '2026-12-01'
name: Escala
nav: Providers
network: true
overview: 'Escala is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, CRM, Artificial Intelligence, Sales, and Insurance.


  Escala''s developer surface includes support, pricing, and 6 more developer resources.'
plans:
- name: Escala Plans Pricing
  plan_count: 3
  slug: escala-plans-pricing
random_paper: 17
score:
  band: minimal
  composite: 8.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.36
      facet: regulatory
      mean: 16.6
      score: 0.9
      weight: 0.15
    base: 10.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.51
  coverage:
    artifact_dirs: 8
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - latin-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 0.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Escala Domain Security
  slug: escala-domain-security
  summary_line: TLSv1.2 · DMARC
slug: escala
tags:
- Company
- CRM
- Artificial Intelligence
- Sales
- Insurance
- Latin America
website: https://escala.com
---
