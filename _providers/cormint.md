---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - rate-limits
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/cormint/plans/cormint-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/cormint-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/cormint/rate-limits/cormint-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cormint-rate-limits.yml
- group: company
  title: ''
  type: Blog
  url: https://www.cormint.com/engineering/
- group: auth
  href: https://artifacts.apis.io/cormint/security/cormint-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cormint-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.cormint.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.cormint.com/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.cormint.com/terms/
- group: operate
  title: ''
  type: Contact
  url: https://www.cormint.com/contact/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Cormint-Data-Systems
- group: other
  title: ''
  type: Profile
  url: https://forgeglobal.com/cormint_stock/
- group: agent
  href: https://artifacts.apis.io/cormint/llms/cormint-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cormint-llms.txt
- group: commercial
  href: https://artifacts.apis.io/cormint/terms/cormint-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cormint-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cormint/privacy/cormint-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cormint-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cormint/eligibility/cormint-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cormint-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/cormint/ai-preferences/cormint-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/cormint-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/cormint/data-license/cormint-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/cormint-data-license.yml
coverage:
  checked: '2026-08-11'
  detail: Cormint is a vertically integrated power and data-center infrastructure owner-operator — 130 MW energized at Fort Blocks in West Texas, a 58 MW second site under construction — whose entire public web presence is six static marketing pages listed in its own sitemap, with no developer section, no API, and no machine-readable artifact anywhere; the only non-marketing host, dashboard.cormint.com, redirects to a Google Workspace sign-in restricted to the cormint.com domain.
  evidence:
  - status: 200
    url: https://www.cormint.com/sitemap-0.xml
  - status: 404
    url: https://www.cormint.com/openapi.json
  - status: 404
    url: https://www.cormint.com/.well-known/api-catalog
  - status: 404
    url: https://www.cormint.com/.well-known/agent-card.json
  - status: 404
    url: https://www.cormint.com/llms.txt
  - status: 200
    url: https://api.github.com/orgs/Cormint-Data-Systems/repos
  reason: not-a-software-company
  state: none
created: '2026-08-11'
description: 'Cormint Data Systems, Inc. is a Texas-based, vertically integrated developer and operator of power infrastructure for large-scale data centers and compute. The company designs, manufactures, deploys and operates its own electrical and site infrastructure in-house — from PDU wiring and PLC controls through transformer integration and substation work — and runs 130 MW energized today at its Fort Blocks site near Fort Stockton in West Texas, with a second 58 MW site (Bobcat) under construction near Orange Grove in ERCOT Load Zone South and a stated pipeline of roughly 370 MW across 707 controlled acres. Cormint built the operating platform in bitcoin mining, where it reports power costs of 2.3–3.1 cents per kWh and a #1 peer ranking on cost efficiency, and is now positioning the same platform for AI and HPC workloads as a colocation and EPC-style infrastructure owner-operator. It is an energy and data-center infrastructure business rather than a software vendor: it publishes no
  developer portal, no API, and no machine-readable specification of any kind.'
image: https://www.cormint.com/media/social-card-cormint-v1.png
layout: provider
modified: '2026-10-06'
name: Cormint
nav: Providers
network: true
overview: 'Cormint is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Data Center, Power Infrastructure, Energy, and Bitcoin Mining.


  Cormint''s developer surface includes engineering blog and 15 more developer resources.'
plans:
- name: Cormint Plans Pricing
  plan_count: 0
  slug: cormint-plans-pricing
random_paper: 4
rate_limits:
- limit_count: 0
  name: Cormint Rate Limits
  slug: cormint-rate-limits
score:
  band: emerging
  composite: 11.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.9
      facet: regulatory
      mean: 13.2
      score: 7.2
      weight: 0.15
    base: 12.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.38
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 11.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 7.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cormint/cormint-2026-09-02T145144.png
security:
- kind: domain-security
  name: Cormint Domain Security
  slug: cormint-domain-security
  summary_line: TLSv1.3
slug: cormint
tags:
- Company
- Data Center
- Power Infrastructure
- Energy
- Bitcoin Mining
- AI Infrastructure
- High Performance Computing
- Colocation
- Texas
website: https://www.cormint.com/
---
