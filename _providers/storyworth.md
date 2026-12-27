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
  href: https://artifacts.apis.io/storyworth/plans/storyworth-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/storyworth-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/storyworth/llms/storyworth-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/storyworth-llms.txt
- group: other
  href: https://artifacts.apis.io/storyworth/hosts/storyworth-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/storyworth-hosts.yml
- group: other
  href: https://artifacts.apis.io/storyworth/vendors/storyworth-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/storyworth-vendors.yml
- group: auth
  href: https://artifacts.apis.io/storyworth/security/storyworth-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/storyworth-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.storyworth.com
- group: company
  title: ''
  type: Blog
  url: https://welcome.storyworth.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://welcome.storyworth.com/storyworth-pricing/
- group: operate
  title: ''
  type: Support
  url: https://help.storyworth.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://help.storyworth.com/en_US/getting-started
- group: start
  title: ''
  type: Login
  url: https://www.storyworth.com/hello-again?hero
- group: commercial
  title: ''
  type: TermsOfService
  url: https://welcome.storyworth.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://welcome.storyworth.com/legal/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/storyworth
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://welcome.storyworth.com/legal/privacy-policy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://welcome.storyworth.com/legal/privacy-policy
coverage:
  checked: '2026-12-23'
  detail: Storyworth is a consumer memoir-book subscription whose site, help center (Helpjuice) and GitHub org publish no API, SDK, developer docs or contract; contract discovery on www, welcome, help and api.storyworth.com found nothing, and api.storyworth.com does not resolve.
  evidence:
  - status: 200
    url: https://www.storyworth.com/
  - status: 200
    url: https://help.storyworth.com/en_US/getting-started
  - status: 200
    url: https://github.com/storyworth
  - status: 404
    url: https://www.storyworth.com/.well-known/security.txt
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: 'Storyworth (StoryWorth, Inc., Claymont, Delaware; Y Combinator-backed) is a consumer memoir service: it sends a storyteller a weekly question by email or text for a year, collects answers written online, by email reply or recorded over the phone with automatic transcription, and prints the stories with photos as a hardcover keepsake book. It also offers Storyworth Celebrations. Storyworth publishes no public developer API, SDK or machine-readable contract.'
image: https://cdn.prod.website-files.com/615c0fadc8e1d78fcc34e6f0/61957a7123c75c270fea2676_open_graph_image-min.png
layout: provider
modified: '2026-12-23'
name: Storyworth
nav: Providers
network: true
overview: 'Storyworth is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Memoirs, Storytelling, and Printing.


  Storyworth''s developer surface includes engineering blog, pricing, support, getting-started guide, and 12 more developer resources.'
plans:
- name: Storyworth Plans Pricing
  plan_count: 3
  slug: storyworth-plans-pricing
random_paper: 21
score:
  band: emerging
  composite: 22.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.63
      facet: regulatory
      mean: 15.1
      score: 19.3
      weight: 0.15
    base: 22.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.85
  coverage:
    artifact_dirs: 8
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 55.4
    operational_transparency: 4.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Storyworth Domain Security
  slug: storyworth-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: storyworth
tags:
- Company
- Consumer
- Memoirs
- Storytelling
- Printing
- Books
- Gifts
- Family
website: https://www.storyworth.com
---
