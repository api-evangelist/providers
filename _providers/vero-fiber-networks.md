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
- group: agent
  href: https://artifacts.apis.io/vero-fiber-networks/llms/vero-fiber-networks-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vero-fiber-networks-llms.txt
- group: other
  href: https://artifacts.apis.io/vero-fiber-networks/hosts/vero-fiber-networks-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/vero-fiber-networks-hosts.yml
- group: other
  href: https://artifacts.apis.io/vero-fiber-networks/vendors/vero-fiber-networks-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/vero-fiber-networks-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/forgeglobal
- group: auth
  href: https://artifacts.apis.io/vero-fiber-networks/security/vero-fiber-networks-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vero-fiber-networks-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.verofiber.com/
- group: company
  title: ''
  type: About
  url: https://www.verofiber.com/about-us
- group: operate
  title: ''
  type: Support
  url: https://www.verofiber.com/contact-us
- group: operate
  title: ''
  type: FAQ
  url: https://www.verofiber.com/faqs
- group: company
  title: ''
  type: Newsroom
  url: https://www.verofiber.com/news
- group: company
  title: ''
  type: Careers
  url: https://www.verofiber.com/careers
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.verofiber.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.verofiber.com/agreements-policy-documents-and-tariffs
- group: start
  title: ''
  type: SignUp
  url: https://connect.verofiber.com/index.php?r=qualify
- group: start
  title: ''
  type: Login
  url: https://account.verofiber.com/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/vero-networks/
- group: other
  title: ''
  type: Listing
  url: https://forgeglobal.com/vero-fiber-networks_stock/
created: '2026-12-24'
description: Vero Networks (Vero Fiber) is a US fiber-optic broadband provider formed to serve unserviced and underserved, largely rural communities, offering Gigabit fiber internet with no data caps or contracts, home WiFi, business, education, MDU and dark fiber infrastructure services across California, Colorado, Montana, Oregon, Texas and southern states, including the Clearnetworx and TEC companies. Its public site documents consumer and business services; no public developer API is published.
image: https://cdn.prod.website-files.com/65971beed39ae47269f7d9c3/65a058b90b37d66d83833ac5_Favicon256.png
layout: provider
modified: '2026-12-24'
name: Vero Networks
nav: Providers
network: true
overview: 'Vero Networks is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Telecommunications, Fiber Internet, Broadband, and Internet Service Provider.


  Vero Networks'' developer surface includes support, FAQ, signup flow, and 14 more developer resources.'
plans:
- name: Vero Networks Plans Pricing
  plan_count: 0
  slug: vero-fiber-networks-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 0
  name: Vero Networks Rate Limits
  slug: vero-fiber-networks-rate-limits
score:
  band: minimal
  composite: 11.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.81
      facet: regulatory
      mean: 20.4
      score: 8.3
      weight: 0.15
    base: 12.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.0
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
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
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 8.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Vero Networks Domain Security
  slug: vero-fiber-networks-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: vero-fiber-networks
tags:
- Company
- Telecommunications
- Fiber Internet
- Broadband
- Internet Service Provider
- Rural Connectivity
- Dark Fiber
website: https://www.verofiber.com/
---
