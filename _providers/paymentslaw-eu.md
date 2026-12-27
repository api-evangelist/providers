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
    consent_identity: signal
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 3.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Provides searchable access to EU payments legislation via a web interface. Documentation at the licensing page.
  name: Payments Law API
  slug: payments-law-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/paymentslaw-eu/plans/paymentslaw-eu-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/paymentslaw-eu-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/paymentslaw-eu/llms/paymentslaw-eu-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/paymentslaw-eu-llms.txt
- group: agent
  href: https://artifacts.apis.io/paymentslaw-eu/well-known/paymentslaw-eu-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/paymentslaw-eu-well-known.yml
- group: other
  href: https://artifacts.apis.io/paymentslaw-eu/hosts/paymentslaw-eu-hosts.yml
  title: ''
  type: Hosts
  url: hosts/paymentslaw-eu-hosts.yml
- group: other
  href: https://artifacts.apis.io/paymentslaw-eu/vendors/paymentslaw-eu-vendors.yml
  title: ''
  type: Vendors
  url: vendors/paymentslaw-eu-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://paymentslaw.eu/privacy/
- group: commercial
  title: ''
  type: Pricing
  url: https://paymentslaw.eu/pricing/
- group: operate
  title: ''
  type: ChangeLog
  url: https://paymentslaw.eu/changelog/
- group: auth
  href: https://artifacts.apis.io/paymentslaw-eu/security/paymentslaw-eu-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/paymentslaw-eu-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://paymentslaw.eu/
coverage:
  checked: '2026-11-20'
  detail: The site provides only a searchable legal reference with no public API or developer program.
  evidence:
  - status: 200
    url: https://paymentslaw.eu/
  reason: no-developer-program
  state: none
created: '2026-11-20'
description: EU Payments Law provides free, searchable access to EU payments legislation, allowing users to read, compare, and cite provisions such as PSD2, PSD3, PSR, and other directives. The site offers AI‑assisted answers, detailed legal status, and links to original sources without requiring an account.
image: https://paymentslaw.eu/og/site.png
layout: provider
modified: '2026-11-20'
name: EU Payments Law
nav: Providers
network: true
overview: 'EU Payments Law is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Payments, Law, EU, Legislation, and Compliance.


  EU Payments Law''s developer surface includes pricing, changelog, and 8 more developer resources.'
plans:
- name: EU Payments Law Plans Pricing
  plan_count: 4
  slug: paymentslaw-eu-plans-pricing
random_paper: 28
score:
  band: emerging
  composite: 13.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.8
      facet: regulatory
      mean: 19.5
      score: 7.5
      weight: 0.15
    base: 14.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.15
  coverage:
    artifact_dirs: 10
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 64.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.2
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 7.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: EU Payments Law Domain Security
  slug: paymentslaw-eu-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: paymentslaw-eu
tags:
- Payments
- Law
- EU
- Legislation
- Compliance
website: https://paymentslaw.eu/
---
