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
  href: https://artifacts.apis.io/ktcrystals-com/llms/ktcrystals-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ktcrystals-com-llms.txt
- group: other
  href: https://artifacts.apis.io/ktcrystals-com/hosts/ktcrystals-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ktcrystals-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/ktcrystals-com/vendors/ktcrystals-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ktcrystals-com-vendors.yml
- group: company
  title: ''
  type: Blog
  url: https://ktcrystals.com/blog
- group: auth
  href: https://artifacts.apis.io/ktcrystals-com/security/ktcrystals-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ktcrystals-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ktcrystals.com/
coverage:
  detail: KT Crystals is a wholesale supplier with no public API documented.
  evidence:
  - status: 200
    url: https://ktcrystals.com/
  reason: not-a-software-company
  state: none
created: '2026-11-14'
description: KT Crystals is a wholesale supplier of crystal jewelry and accessories, offering a catalog of over 100 bracelet styles, raw crystal materials, beads, and custom packaging solutions. The site provides detailed product listings, SKU references, and a quotation request system for retailers and buyers worldwide, emphasizing sourcing from the Ketang region in Guangdong, China.
layout: provider
modified: '2026-11-14'
name: KT Crystals
nav: Providers
network: true
overview: 'KT Crystals is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Wholesale, Crystal, Jewelry, Supplier, and Retail.


  KT Crystals'' developer surface includes engineering blog and 5 more developer resources.'
random_paper: 32
score:
  band: minimal
  composite: 3.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 5.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.87
  coverage:
    artifact_dirs: 10
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 51.8
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 3.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ktcrystals-com/ktcrystals-com-2026-12-08T223518.png
security:
- kind: domain-security
  name: KT Crystals Domain Security
  slug: ktcrystals-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ktcrystals-com
tags:
- Wholesale
- Crystal
- Jewelry
- Supplier
- Retail
website: https://ktcrystals.com/
---
