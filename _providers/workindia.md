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
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/workindia/plans/workindia-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/workindia-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/workindia/llms/workindia-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/workindia-llms.txt
- group: agent
  href: https://artifacts.apis.io/workindia/well-known/workindia-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/workindia-well-known.yml
- group: other
  href: https://artifacts.apis.io/workindia/hosts/workindia-hosts.yml
  title: ''
  type: Hosts
  url: hosts/workindia-hosts.yml
- group: other
  href: https://artifacts.apis.io/workindia/vendors/workindia-vendors.yml
  title: ''
  type: Vendors
  url: vendors/workindia-vendors.yml
- group: build
  href: https://artifacts.apis.io/workindia/packages/workindia-packages.yml
  title: ''
  type: SDKs
  url: packages/workindia-packages.yml
- group: build
  href: https://artifacts.apis.io/workindia/packages/workindia-packages.yml
  title: ''
  type: Packages
  url: packages/workindia-packages.yml
- group: start
  title: ''
  type: Login
  url: https://www.workindia.in/employers-v2/signin/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/workindia
- group: auth
  href: https://artifacts.apis.io/workindia/security/workindia-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/workindia-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.workindia.in/
- group: docs
  title: ''
  type: Documentation
  url: https://www.workindia.in/about/
- group: company
  title: ''
  type: Blog
  url: https://blogs.workindia.in/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.workindia.in/pricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.workindia.in/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.workindia.in/privacy/
- group: operate
  title: ''
  type: Support
  url: https://www.workindia.in/contact/
created: '2026-12-17'
description: WorkIndia is India’s largest blue‑collar and gray‑collar job portal, connecting millions of job seekers with employers. The technology‑driven recruitment marketplace provides meaningful livelihoods, offering hiring solutions, pricing plans, and a suite of tools for businesses across the country. It serves over 2.6 crore Indians and thousands of SMBs, empowering blue‑collar workers with direct access to job opportunities.
image: https://resources.workindia.in/employer_marketing/images_webp/og-wi-logo.webp
layout: provider
modified: '2026-12-17'
name: WorkIndia
nav: Providers
network: true
overview: 'WorkIndia is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Hiring Platform, Bulk Hiring, and Candidate Verification.


  WorkIndia''s developer surface includes documentation, engineering blog, pricing, support, and 13 more developer resources.'
plans:
- name: WorkIndia Plans Pricing
  plan_count: 3
  slug: workindia-plans-pricing
random_paper: 8
score:
  band: emerging
  composite: 22.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 22.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.11
  coverage:
    artifact_dirs: 10
    catalog_earned: 34.0
    catalog_earned_first_party: 12.0
    catalog_gap: 81.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 46.4
    operational_transparency: 4.8
  previous_composite: 22.1
  provenance:
    mcp: unknown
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
security:
- kind: domain-security
  name: WorkIndia Domain Security
  slug: workindia-domain-security
  summary_line: TLSv1.3 · DMARC
slug: workindia
tags:
- Hiring Platform
- Bulk Hiring
- Candidate Verification
website: https://www.workindia.in/
---
