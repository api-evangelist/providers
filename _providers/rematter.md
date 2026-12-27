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
api_count: 1
apis:
- description: API for the ReSpark (formerly ReMatter) scrap metal recycling platform, documented at https://docs.rematter.com/
  name: ReMatter API
  slug: rematter-api
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://respark.com/
- group: other
  href: https://artifacts.apis.io/rematter/vendors/rematter-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/rematter-vendors.yml
- group: agent
  href: https://artifacts.apis.io/rematter/llms/rematter-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rematter-llms.txt
- group: other
  href: https://artifacts.apis.io/rematter/hosts/rematter-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/rematter-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://respark.com/terms-of-use
- group: auth
  title: ''
  type: Security
  url: https://respark.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://respark.com/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://respark.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://respark.com/blog
- group: docs
  title: ''
  type: Documentation
  url: https://docs.rematter.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ReMatter
- group: auth
  href: https://artifacts.apis.io/rematter/security/rematter-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rematter-domain-security.yml
coverage:
  checked: '2026-12-24'
  detail: docs.rematter.com is a JavaScript-rendered documentation app (the served HTML is a loading shell); llms.txt, openapi.json and sitemap.xml all return 403, so no machine-readable spec could be read.
  evidence:
  - status: 200
    url: https://docs.rematter.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-20'
description: 'ReSpark, formerly ReMatter, makes all-in-one software for scrap metal recyclers: scale ticketing, inventory, dispatch, logistics, finance and AI agents, used by more than 1,000 recyclers. rematter.com now redirects to respark.com. Its developer documentation lives at docs.rematter.com.'
image: https://respark.com/images/og-image.png
layout: provider
modified: '2026-12-20'
name: ReSpark (formerly ReMatter)
nav: Providers
network: true
overview: 'ReSpark (formerly ReMatter) is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Recycling, Scrap Metal, Logistics, AI Agents, and Software-as-a-Service.


  ReSpark (formerly ReMatter)''s developer surface includes pricing, engineering blog, documentation, and 9 more developer resources.'
random_paper: 28
score:
  band: emerging
  composite: 15.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 15.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.72
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 64.3
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: ReSpark (formerly ReMatter) Domain Security
  slug: rematter-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: rematter
tags:
- Recycling
- Scrap Metal
- Logistics
- AI Agents
- Software-as-a-Service
website: https://respark.com/
---
