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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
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
  score: 10.6
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/jobsai-cz/well-known/jobsai-cz-jobsai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/jobsai-cz-jobsai-security.txt
- group: commercial
  href: https://artifacts.apis.io/jobsai-cz/plans/jobsai-cz-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/jobsai-cz-plans-pricing.yml
- group: auth
  title: ''
  type: Security
  url: https://www.jobsai.cz/bezpecnost
- group: agent
  href: https://artifacts.apis.io/jobsai-cz/llms/jobsai-cz-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/jobsai-cz-llms.txt
- group: auth
  href: https://artifacts.apis.io/jobsai-cz/well-known/jobsai-cz-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/jobsai-cz-security.txt
- group: agent
  href: https://artifacts.apis.io/jobsai-cz/well-known/jobsai-cz-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/jobsai-cz-well-known.yml
- group: other
  href: https://artifacts.apis.io/jobsai-cz/hosts/jobsai-cz-hosts.yml
  title: ''
  type: Hosts
  url: hosts/jobsai-cz-hosts.yml
- group: other
  href: https://artifacts.apis.io/jobsai-cz/vendors/jobsai-cz-vendors.yml
  title: ''
  type: Vendors
  url: vendors/jobsai-cz-vendors.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://jobsai.cz/cs/pricing
- group: auth
  href: https://artifacts.apis.io/jobsai-cz/security/jobsai-cz-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/jobsai-cz-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/jobsai-cz/security/jobsai-cz-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jobsai-cz-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://jobsai.cz/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://jobsai.cz/
  reason: no-developer-program
  state: none
created: '2026-11-12'
description: JobsAI is a Czech AI‑powered job search platform operated by Saleryon s.r.o. It allows users to find employment opportunities using natural‑language queries, supporting multiple languages (Czech, English, German, Slovak, Ukrainian). The service indexes job listings from various employers and presents them with AI‑enhanced relevance, offering features such as location‑based filtering, contract type selection, and direct applications. The platform targets job seekers and recruiters in the Czech market, leveraging artificial intelligence to improve matching efficiency and user experience.
layout: provider
modified: '2026-11-12'
name: Saleryon s.r.o.
nav: Providers
network: true
overview: 'Saleryon s.r.o. is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Job Search, Czech, Recruiting, and Platform.


  Saleryon s.r.o.''s developer surface includes pricing and 11 more developer resources.'
plans:
- name: Saleryon s.r.o. Plans Pricing
  plan_count: 3
  slug: jobsai-cz-plans-pricing
random_paper: 18
score:
  band: emerging
  composite: 14.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.38
      facet: regulatory
      mean: 15.1
      score: 17.6
      weight: 0.15
    base: 14.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.66
  coverage:
    artifact_dirs: 9
    catalog_earned: 37.0
    catalog_earned_first_party: 12.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 62.5
    operational_transparency: 9.5
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - czech-republic
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.7
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/jobsai-cz/jobsai-cz-2026-12-08T221922.png
security:
- kind: domain-security
  name: Saleryon s.r.o. Domain Security
  slug: jobsai-cz-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Saleryon s.r.o. Vulnerability Disclosure
  slug: jobsai-cz-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: jobsai-cz
tags:
- Artificial Intelligence
- Job Search
- Czech
- Recruiting
- Platform
website: https://jobsai.cz/
---
