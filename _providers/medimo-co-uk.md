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
api_count: 1
apis:
- description: MediMo provides a Model Context Protocol (MCP) endpoint for AI assistants to access public clinic listing data as described on the documentation page.
  name: MediMo MCP API
  slug: medimo-mcp-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/medimo-co-uk/plans/medimo-co-uk-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/medimo-co-uk-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/medimo-co-uk/llms/medimo-co-uk-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/medimo-co-uk-llms.txt
- group: other
  href: https://artifacts.apis.io/medimo-co-uk/hosts/medimo-co-uk-hosts.yml
  title: ''
  type: Hosts
  url: hosts/medimo-co-uk-hosts.yml
- group: other
  href: https://artifacts.apis.io/medimo-co-uk/vendors/medimo-co-uk-vendors.yml
  title: ''
  type: Vendors
  url: vendors/medimo-co-uk-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://medimo.co.uk/terms/patient/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://medimo.co.uk/terms/patient/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://medimo.co.uk/pricing
- group: start
  title: ''
  type: Login
  url: https://medimo.co.uk/login
- group: docs
  title: ''
  type: Documentation
  url: https://medimo.co.uk/docs/mcp
- group: auth
  href: https://artifacts.apis.io/medimo-co-uk/security/medimo-co-uk-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/medimo-co-uk-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://medimo.co.uk/
coverage:
  checked: '2026-11-18'
  detail: MCP endpoint is protected by Cloudflare bot challenge, preventing access to the contract.
  evidence:
  - status: 403
    url: https://medimo.co.uk/mcp
  reason: auth-required
  state: gated
created: '2026-11-18'
description: MediMo is a UK‑based online booking platform that connects patients with private physiotherapy, chiropractic and osteopathy clinics. By integrating with clinic diary systems such as Cliniko, Nookal and PracticeHub, MediMo shows real‑time appointment availability and lets users book and pay in a single step, at the same price as booking directly. The service is free for patients and funded by commissions from clinics for new referrals, aiming to simplify access to private musculoskeletal care across the UK.
image: https://medimo.co.uk/img/og-homepage.jpg
layout: provider
modified: '2026-11-18'
name: MediMo
nav: Providers
network: true
overview: 'MediMo is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Booking, Physiotherapy, and United Kingdom.


  MediMo''s developer surface includes pricing, documentation, and 9 more developer resources.'
plans:
- name: MediMo Plans Pricing
  plan_count: 4
  slug: medimo-co-uk-plans-pricing
random_paper: 39
score:
  band: emerging
  composite: 20.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 12.1
      score: 8.7
      weight: 0.15
    base: 20.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.12
  coverage:
    artifact_dirs: 9
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 64.3
    operational_transparency: 0.0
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
  previous_composite: 20.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/medimo-co-uk/medimo-co-uk-2026-12-08T230551.png
security:
- kind: domain-security
  name: MediMo Domain Security
  slug: medimo-co-uk-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: medimo-co-uk
tags:
- Company
- Healthcare
- Booking
- Physiotherapy
- United Kingdom
website: https://medimo.co.uk/
---
