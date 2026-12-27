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
  href: https://artifacts.apis.io/renegade-plastics/llms/renegade-plastics-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/renegade-plastics-llms.txt
- group: other
  href: https://artifacts.apis.io/renegade-plastics/hosts/renegade-plastics-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/renegade-plastics-hosts.yml
- group: other
  href: https://artifacts.apis.io/renegade-plastics/vendors/renegade-plastics-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/renegade-plastics-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://renegadeplastics.com/News
- group: auth
  href: https://artifacts.apis.io/renegade-plastics/security/renegade-plastics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/renegade-plastics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://renegadeplastics.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://renegadeplastics.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://renegadeplastics.com/terms-and-conditions/
- group: company
  title: ''
  type: About
  url: https://renegadeplastics.com/about/
- group: company
  title: ''
  type: Blog
  url: https://renegadeplastics.com/blog/
coverage:
  checked: '2026-12-20'
  detail: Renegade Plastics provides no public API surface; attempts to fetch OpenAPI spec returned 404.
  evidence:
  - status: 404
    url: https://renegadeplastics.com/openapi.json
  reason: tenant-only
  state: none
created: '2026-12-20'
description: Renegade Plastics provides fully recyclable coated fabrics and tarps for industrial, agricultural, sports, and construction applications. Founded by a former irrigation plastics engineer, the company focuses on circular material solutions, offering products that are recyclable, cleaner, and designed for a sustainable future. Based in Denver, CO and Green Bay, WI, Renegade Plastics serves customers seeking environmentally friendly alternatives to traditional PVC fabrics, emphasizing durability, performance, and reduced waste.
image: https://renegadeplastics.com/wp-content/uploads/2022/12/RPL_logo.png
layout: provider
modified: '2026-12-20'
name: Renegade Plastics
nav: Providers
network: true
overview: 'Renegade Plastics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Textiles, Sustainability, Recyclable Materials, and Industrial Fabrics.


  Renegade Plastics'' developer surface includes engineering blog and 9 more developer resources.'
random_paper: 19
score:
  band: minimal
  composite: 8.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 9.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.58
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 57.1
    operational_transparency: 0.0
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
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Renegade Plastics Domain Security
  slug: renegade-plastics-domain-security
  summary_line: TLSv1.3 · DMARC
slug: renegade-plastics
tags:
- Company
- Textiles
- Sustainability
- Recyclable Materials
- Industrial Fabrics
website: https://renegadeplastics.com/
---
