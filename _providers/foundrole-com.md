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
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Found Role offers AI‑powered job search tools; public API documentation is not publicly available.
  name: Found Role API
  slug: found-role-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/foundrole-com/plans/foundrole-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/foundrole-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/foundrole-com/llms/foundrole-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/foundrole-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/foundrole-com/well-known/foundrole-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/foundrole-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/foundrole-com/hosts/foundrole-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/foundrole-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/foundrole-com/vendors/foundrole-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/foundrole-com-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://www.foundrole.com/sign-in
- group: auth
  href: https://artifacts.apis.io/foundrole-com/security/foundrole-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/foundrole-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://foundrole.com/
- group: company
  title: ''
  type: Blog
  url: https://www.foundrole.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.foundrole.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.foundrole.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.foundrole.com/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://www.foundrole.com/contact-us
created: '2026-11-08'
description: Found Role provides AI‑powered job search and career tools that fact‑check job postings for authenticity, salary market data, and sponsorship eligibility. The remote‑first team combines recruitment expertise with software engineering to help job seekers filter out ghost listings, compare pay, and verify H‑1B sponsorship, offering free core features and paid premium options. Their platform includes a resume builder, job tracker, and salary comparison tools, aiming to make the job‑search process transparent and efficient.
image: https://www.foundrole.com/og/pimnzb/ai-job-search-career-tools-87d83a444c1e12ac.png
layout: provider
modified: '2026-11-08'
name: Found Role
nav: Providers
network: true
overview: 'Found Role is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Job Search, Career Tools, Recruiting, and Software-as-a-Service.


  Found Role''s developer surface includes engineering blog, pricing, support, and 10 more developer resources.'
plans:
- name: Found Role Plans Pricing
  plan_count: 2
  slug: foundrole-com-plans-pricing
random_paper: 18
score:
  band: emerging
  composite: 18.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 18.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.32
  coverage:
    artifact_dirs: 11
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.3
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/foundrole-com/foundrole-com-2026-12-08T210610.png
security:
- kind: domain-security
  name: Found Role Domain Security
  slug: foundrole-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: foundrole-com
tags:
- Artificial Intelligence
- Job Search
- Career Tools
- Recruiting
- Software-as-a-Service
website: https://foundrole.com/
---
