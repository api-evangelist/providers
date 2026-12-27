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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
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
  score: 6.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/hired/llms/hired-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hired-llms.txt
- group: agent
  href: https://artifacts.apis.io/hired/well-known/hired-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hired-well-known.yml
- group: other
  href: https://artifacts.apis.io/hired/hosts/hired-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hired-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.lhh.com/en-us/terms-of-use
- group: start
  title: ''
  type: SignUp
  url: http://register.lhh.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.lhh.com/en-us/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.lhh.com/en-us/about-us/newsroom
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/forgeglobal
- group: auth
  href: https://artifacts.apis.io/hired/security/hired-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hired-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.lhh.com/en-us/about-us/our-story
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://www.lhh.com/en-us/about-us/our-story
  - status: null
    url: https://forgeglobal.com/hired_stock/
  reason: no-developer-program
  state: none
created: '2026-12-03'
description: Hired is a talent acquisition platform that connects job seekers with employers, offering tools for candidate sourcing, interview scheduling, and analytics. The company provides APIs for job listings, applicant tracking, and recruitment workflow automation, enabling integration with HR systems and third‑party services.
layout: provider
modified: '2026-12-03'
name: Hired
nav: Providers
network: true
overview: 'Hired is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Recruiting, Talent Acquisition, and Human Resources.


  Hired''s developer surface includes signup flow and 9 more developer resources.'
random_paper: 4
score:
  band: minimal
  composite: 8.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.21
      facet: regulatory
      mean: 18.8
      score: 17.4
      weight: 0.15
    base: 8.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.27
  coverage:
    artifact_dirs: 10
    catalog_earned: 20.0
    catalog_earned_first_party: 0.0
    catalog_gap: 95.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 44.6
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.3
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hired/hired-2026-12-08T214734.png
security:
- kind: domain-security
  name: Hired Domain Security
  slug: hired-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: hired
tags:
- Company
- Recruiting
- Talent Acquisition
- Human Resources
website: https://www.lhh.com/en-us/about-us/our-story
---
