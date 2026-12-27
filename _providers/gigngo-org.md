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
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 22.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/gigngo-org/plans/gigngo-org-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/gigngo-org-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/gigngo-org/llms/gigngo-org-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gigngo-org-llms.txt
- group: agent
  href: https://artifacts.apis.io/gigngo-org/well-known/gigngo-org-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/gigngo-org-well-known.yml
- group: other
  href: https://artifacts.apis.io/gigngo-org/hosts/gigngo-org-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gigngo-org-hosts.yml
- group: other
  href: https://artifacts.apis.io/gigngo-org/vendors/gigngo-org-vendors.yml
  title: ''
  type: Vendors
  url: vendors/gigngo-org-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/gigngo
- group: auth
  href: https://artifacts.apis.io/gigngo-org/security/gigngo-org-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gigngo-org-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gigngo.org/
- group: commercial
  title: ''
  type: Pricing
  url: https://gigngo.org/pricing
- group: operate
  title: ''
  type: Support
  url: https://gigngo.org/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://gigngo.org/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://gigngo.org/privacy
coverage:
  checked: '2026-11-10'
  detail: GigNGo provides no public API documentation or machine-readable contracts.
  evidence:
  - status: 200
    url: https://gigngo.org/
  reason: no-developer-program
  state: none
created: '2026-11-10'
description: GigNGo is a platform that connects local service providers with homeowners, allowing users to view video introductions, read neighbor reviews, and post job requests for free. It emphasizes transparency by showing who will knock on your door before they arrive, fostering trust and safety in the gig economy.
image: https://gigngo.org/images/gigngo-og-square.png?v=4
layout: provider
modified: '2026-11-10'
name: GigNGo
nav: Providers
network: true
overview: 'GigNGo is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include neighbor hiring and no commission.


  GigNGo''s developer surface includes pricing, support, and 10 more developer resources.'
plans:
- name: GigNGo Plans Pricing
  plan_count: 1
  slug: gigngo-org-plans-pricing
random_paper: 8
score:
  band: emerging
  composite: 15.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 15.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.97
  coverage:
    artifact_dirs: 9
    catalog_earned: 30.0
    catalog_earned_first_party: 8.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 57.1
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.0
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
screenshot: https://apis.io/screenshots/gigngo-org/gigngo-org-2026-12-08T212347.png
security:
- kind: domain-security
  name: GigNGo Domain Security
  slug: gigngo-org-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: gigngo-org
tags:
- neighbor hiring
- no commission
website: https://gigngo.org/
---
