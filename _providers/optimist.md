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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Newsroom
  url: https://www.optimist.in/blogs/news/best-ac-in-india/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.optimist.in/feeds/category/air-conditioning-two-rooms
- group: docs
  title: ''
  type: Documentation
  url: https://dev.optimist.in/
- group: agent
  href: https://artifacts.apis.io/optimist/llms/optimist-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/optimist-llms.txt
- group: other
  href: https://artifacts.apis.io/optimist/hosts/optimist-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/optimist-hosts.yml
- group: other
  href: https://artifacts.apis.io/optimist/vendors/optimist-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/optimist-vendors.yml
- group: auth
  href: https://artifacts.apis.io/optimist/security/optimist-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/optimist-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.optimist.in/
- group: company
  title: ''
  type: Blog
  url: https://www.optimist.in/blogs/
- group: operate
  title: ''
  type: Support
  url: https://www.optimist.in/contact-us/
- group: operate
  title: ''
  type: FAQ
  url: https://www.optimist.in/faq/
- group: company
  title: ''
  type: About
  url: https://www.optimist.in/about/
- group: start
  title: ''
  type: Login
  url: https://www.optimist.in/login/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.optimist.in/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.optimist.in/terms/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.optimist.in/privacy-policy/
coverage:
  checked: '2026-12-23'
  detail: Optimist sells air conditioners direct to consumers; its site, its llms.txt index (270 product, technology and buying-guide pages) and the dev.optimist.in mirror of the marketing site document no API, SDK or developer program, and no contract was found on www, dev, feeds or api hosts.
  evidence:
  - status: 200
    url: https://www.optimist.in/
  - status: 200
    url: https://www.optimist.in/llms.txt
  - status: 200
    url: https://dev.optimist.in/
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Optimist is an Indian consumer-hardware company, founded in 2024 by Ashish Goel and Pranav Chopra and backed by Accel and Arkam Ventures, that designs and sells high-efficiency 5-star inverter split air conditioners built to cool at 50°C outdoor temperatures, sold direct with a companion smart app, smart diagnostics and a B2B fleet offering. It publishes an llms.txt index of its product, technology and buying-guide pages, but no public API, SDK or developer program.
image: https://dasslylombcvx.cloudfront.net/images/benf0-ac-angle.webp
layout: provider
modified: '2026-12-23'
name: Optimist
nav: Providers
network: true
overview: 'Optimist is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Air Conditioning, Consumer Electronics, Energy Efficiency, and HVAC.


  Optimist''s developer surface includes getting-started guide, documentation, engineering blog, support, FAQ, and 11 more developer resources.'
random_paper: 9
score:
  band: emerging
  composite: 16.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 13.2
      score: 12.2
      weight: 0.15
    base: 16.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.68
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 57.1
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 12.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Optimist Domain Security
  slug: optimist-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: optimist
tags:
- Company
- Air Conditioning
- Consumer Electronics
- Energy Efficiency
- HVAC
- India
- Hardware
website: https://www.optimist.in/
---
