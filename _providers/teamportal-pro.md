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
  href: https://artifacts.apis.io/teamportal-pro/plans/teamportal-pro-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/teamportal-pro-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/teamportal-pro/hosts/teamportal-pro-hosts.yml
  title: ''
  type: Hosts
  url: hosts/teamportal-pro-hosts.yml
- group: auth
  href: https://artifacts.apis.io/teamportal-pro/security/teamportal-pro-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/teamportal-pro-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://teamportal.pro/
- group: docs
  title: ''
  type: Documentation
  url: https://teamportal.pro/index.html
- group: start
  title: ''
  type: GettingStarted
  url: https://teamportal.pro/signup.html
- group: operate
  title: ''
  type: Support
  url: https://teamportal.pro/company.html
- group: company
  title: ''
  type: Blog
  url: https://teamportal.pro/articles/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://teamportal.pro/terms.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://teamportal.pro/privacy.html
- group: commercial
  title: ''
  type: Pricing
  url: https://teamportal.pro/pricing.html
coverage:
  checked: '2026-11-25'
  detail: Documentation pages are plain HTML with no machine‑readable OpenAPI, AsyncAPI, GraphQL or other contract files.
  evidence:
  - status: 200
    url: https://teamportal.pro/index.html
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-25'
description: Molantis Team Portal (ООО "МОЛАНТИС") is a Russian IT company developing a cloud-based team work management system. It offers task boards, weekly planners, knowledge bases, messenger, video meetings, and AI‑driven protocols. The product is provided as a subscription service with tiered pricing and can be deployed on‑premises for large organizations. Data is stored on servers located in Russia, with separate databases per client.
image: https://teamportal.pro/og-cover.png
layout: provider
modified: '2026-11-25'
name: Molantis Team Portal
nav: Providers
network: true
overview: 'Molantis Team Portal is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Team Collaboration, Project Management, Russian Company, Software-as-a-Service, and Artificial Intelligence.


  Molantis Team Portal''s developer surface includes documentation, getting-started guide, support, engineering blog, pricing, and 6 more developer resources.'
plans:
- name: Molantis Team Portal Plans Pricing
  plan_count: 7
  slug: teamportal-pro-plans-pricing
random_paper: 23
score:
  band: emerging
  composite: 19.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 20.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.86
  coverage:
    artifact_dirs: 10
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - russia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 19.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Molantis Team Portal Domain Security
  slug: teamportal-pro-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: teamportal-pro
tags:
- Team Collaboration
- Project Management
- Russian Company
- Software-as-a-Service
- Artificial Intelligence
website: https://teamportal.pro/
---
