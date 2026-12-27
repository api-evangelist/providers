---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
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
  href: https://artifacts.apis.io/supercede/plans/supercede-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/supercede-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://supercede.com
- group: company
  title: ''
  type: Blog
  url: https://supercede.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://supercede.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://supercede.com/demo
- group: start
  title: ''
  type: Login
  url: https://supercede.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://supercede.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://supercede.com/privacy
- group: auth
  href: https://artifacts.apis.io/supercede/conformance/supercede-conformance.yml
  title: ''
  type: Compliance
  url: conformance/supercede-conformance.yml
- group: design
  href: https://artifacts.apis.io/supercede/conformance/supercede-conformance.yml
  title: ''
  type: Conformance
  url: conformance/supercede-conformance.yml
- group: auth
  href: https://artifacts.apis.io/supercede/security/supercede-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/supercede-domain-security.yml
created: '2026-07-17'
description: Supercede is a London-based reinsurance intelligence platform that helps cedents (insurers) and reinsurance brokers manage complex reinsurance data, placements, and deals. Its AI-supported software consolidates deals, layers, and placements across brokers into unified programme views for cedents ("Placement Intelligence"), and gives brokers a "Client Workspace" to prepare, standardize, and share client data with the market. The platform emphasizes vendor-neutral integration with existing systems and ISO 27001-aligned data security. Supercede is backed by Seedcamp and operates as a closed B2B SaaS product; no public developer/API surface is published at the time of this profile.
image: https://supercede.com/static2/og_image.jpg
layout: provider
modified: '2026-07-21'
name: Supercede
nav: Providers
network: true
overview: 'Supercede is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Reinsurance, Insurance, Insurtech, and Data.


  Supercede''s developer surface includes engineering blog, pricing, signup flow, and 8 more developer resources.'
plans:
- name: Supercede Plans Pricing
  plan_count: 0
  slug: supercede-plans-pricing
random_paper: 0
score:
  band: emerging
  composite: 16.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.04
      facet: regulatory
      mean: 16.6
      score: 16.9
      weight: 0.15
    base: 15.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.03
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 16.0
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 16.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/supercede/supercede-2026-09-02T161215.png
security:
- kind: domain-security
  name: Supercede Domain Security
  slug: supercede-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: supercede
tags:
- Company
- Reinsurance
- Insurance
- Insurtech
- Data
- Analytics
- Artificial Intelligence
website: https://supercede.com
---
