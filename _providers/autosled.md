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
- group: agent
  href: https://artifacts.apis.io/autosled/llms/autosled-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/autosled-llms.txt
- group: other
  href: https://artifacts.apis.io/autosled/hosts/autosled-hosts.yml
  title: ''
  type: Hosts
  url: hosts/autosled-hosts.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://autosled.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://autosled.com/category/autosled-blog/news/
- group: company
  title: ''
  type: Blog
  url: https://autosled.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/autosled
- group: auth
  href: https://artifacts.apis.io/autosled/security/autosled-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/autosled-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://autosled.com/
- group: other
  href: https://artifacts.apis.io/autosled/privacy/autosled-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/autosled-privacy-policy.yml
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://www.nasdaqprivatemarket.com/
  reason: no-developer-program
  state: none
created: '2026-09-26'
description: Autosled is a marketplace for vehicle shippers and transporters, providing a modern digital platform to manage shipments, payments, and logistics. It connects carriers with customers, offering tools for tracking, quoting, and optimizing transport processes across the United States.
image: https://autosled.com/wp-content/uploads/2021/11/cropped-Untitled-design-83-1-e1603983203766-1.png
layout: provider
modified: '2026-09-26'
name: Autosled
nav: Providers
network: true
overview: 'Autosled is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Logistics, Transportation, Marketplace, and Shipping.


  Autosled''s developer surface includes engineering blog and 8 more developer resources.'
random_paper: 25
score:
  band: minimal
  composite: 8.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.29
      facet: regulatory
      mean: 15.1
      score: 6.5
      weight: 0.15
    base: 9.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.06
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 57.1
    operational_transparency: 4.8
  previous_composite: 8.1
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/autosled/autosled-2026-10-11T101009.png
security:
- kind: domain-security
  name: Autosled Domain Security
  slug: autosled-domain-security
  summary_line: TLSv1.3 · DMARC
slug: autosled
tags:
- Company
- Logistics
- Transportation
- Marketplace
- Shipping
website: https://autosled.com/
---
