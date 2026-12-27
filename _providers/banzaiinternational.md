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
- group: other
  href: https://artifacts.apis.io/banzaiinternational/hosts/banzaiinternational-hosts.yml
  title: ''
  type: Hosts
  url: hosts/banzaiinternational-hosts.yml
- group: other
  href: https://artifacts.apis.io/banzaiinternational/vendors/banzaiinternational-vendors.yml
  title: ''
  type: Vendors
  url: vendors/banzaiinternational-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.banzai.io/newsroom
- group: start
  title: ''
  type: Login
  url: https://www.banzai.io/login
- group: auth
  href: https://artifacts.apis.io/banzaiinternational/security/banzaiinternational-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/banzaiinternational-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.banzai.io
- group: company
  title: ''
  type: Blog
  url: https://www.banzai.io/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.banzai.io/legal/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.banzai.io/legal/privacy-policy
- group: docs
  title: ''
  type: Documentation
  url: https://www.banzai.io/blog
- group: operate
  title: ''
  type: Support
  url: https://www.banzai.io/contact
- group: commercial
  href: https://artifacts.apis.io/banzaiinternational/terms/banzaiinternational-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/banzaiinternational-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/banzaiinternational/privacy/banzaiinternational-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/banzaiinternational-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/banzaiinternational/eligibility/banzaiinternational-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/banzaiinternational-eligibility.yml
coverage:
  checked: '2026-09-27'
  detail: Developer pages return 404 and the site is built on Webflow with no public API documentation.
  evidence:
  - status: 404
    url: https://www.banzai.io/developers
  reason: js-rendered-docs
  state: unreadable
created: '2026-09-27'
description: Banzaiinternational, operating as Banzai, provides data‑driven demand generation solutions through a platform that includes webinar hosting, video creation, and audience engagement tools. The company helps marketers boost event registrations, generate leads, and measure ROI with products like Demio, OpenReel, and its own Banzai suite. It serves B2B customers seeking to improve pipeline conversion and customer engagement across digital channels.
image: https://cdn.prod.website-files.com/61967dbb50eec57a4e7fde97/66463303e4783a19ea8cb2e2_Banzai_OG.jpg
layout: provider
modified: '2026-09-27'
name: Banzaiinternational
nav: Providers
network: true
overview: 'Banzaiinternational is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Marketing, Demand Generation, Webinar, and Video-Content.


  Banzaiinternational''s developer surface includes engineering blog, documentation, support, and 11 more developer resources.'
random_paper: 29
score:
  band: emerging
  composite: 15.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 15.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.26
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 50.0
    operational_transparency: 0.0
  previous_composite: 15.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/banzaiinternational/banzaiinternational-2026-10-11T101538.png
security:
- kind: domain-security
  name: Banzaiinternational Domain Security
  slug: banzaiinternational-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: banzaiinternational
tags:
- Company
- Marketing
- Demand Generation
- Webinar
- Video-Content
website: https://www.banzai.io
---
