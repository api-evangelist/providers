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
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/warmup/llms/warmup-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/warmup-llms.txt
- group: other
  href: https://artifacts.apis.io/warmup/hosts/warmup-hosts.yml
  title: ''
  type: Hosts
  url: hosts/warmup-hosts.yml
- group: other
  href: https://artifacts.apis.io/warmup/vendors/warmup-vendors.yml
  title: ''
  type: Vendors
  url: vendors/warmup-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://www.warmup.co.uk/support
- group: start
  title: ''
  type: SignUp
  url: https://tools.warmup.co.uk/register-warranty
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.warmup.co.uk/privacy-policy
- group: auth
  href: https://artifacts.apis.io/warmup/security/warmup-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/warmup-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.warmup.co.uk/
- group: company
  title: ''
  type: Blog
  url: https://www.warmup.co.uk/blog
- group: commercial
  title: ''
  type: Terms
  url: https://www.warmup.co.uk/terms-and-conditions
- group: company
  title: ''
  type: About
  url: https://www.warmup.co.uk/about
- group: commercial
  href: https://artifacts.apis.io/warmup/terms/warmup-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/warmup-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/warmup/privacy/warmup-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/warmup-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/warmup/eligibility/warmup-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/warmup-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/warmup/ai-preferences/warmup-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/warmup-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/warmup/data-license/warmup-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/warmup-data-license.yml
coverage:
  checked: '2026-10-28'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract found on any discovered host.
  evidence:
  - status: 404
    url: https://www.warmup.co.uk/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-28'
description: Warmup Plc is a UK‑based provider of underfloor heating solutions, offering a range of electric and water‑based heating systems, thermostats, insulation products and related services. The company serves residential and commercial customers, provides trade support, sustainability information, and a blog with heating advice. Warmup’s website showcases product catalogs, technical documentation, and contact options for installers and end‑users.
layout: provider
modified: '2026-10-28'
name: Warmup (underfloor heating)
nav: Providers
network: true
overview: 'Warmup (underfloor heating) is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Underfloor Heating, United Kingdom, Home Improvement, and HVAC.


  Warmup (underfloor heating)''s developer surface includes support, signup flow, engineering blog, terms of service, and 12 more developer resources.'
random_paper: 28
score:
  band: emerging
  composite: 11.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.55
      facet: regulatory
      mean: 15.1
      score: 4.8
      weight: 0.15
    base: 13.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.84
  coverage:
    artifact_dirs: 15
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 51.8
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  previous_composite: 11.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/warmup/warmup-2026-11-03T150006.png
security:
- kind: domain-security
  name: Warmup (underfloor heating) Domain Security
  slug: warmup-domain-security
  summary_line: TLSv1.3 · HSTS
slug: warmup
tags:
- Company
- Underfloor Heating
- United Kingdom
- Home Improvement
- HVAC
website: https://www.warmup.co.uk/
---
