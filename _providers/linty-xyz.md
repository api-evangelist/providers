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
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-12'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/linty-xyz/llms/linty-xyz-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/linty-xyz-llms.txt
- group: other
  href: https://artifacts.apis.io/linty-xyz/hosts/linty-xyz-hosts.yml
  title: ''
  type: Hosts
  url: hosts/linty-xyz-hosts.yml
- group: other
  href: https://artifacts.apis.io/linty-xyz/vendors/linty-xyz-vendors.yml
  title: ''
  type: Vendors
  url: vendors/linty-xyz-vendors.yml
- group: auth
  href: https://artifacts.apis.io/linty-xyz/security/linty-xyz-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/linty-xyz-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://linty.xyz/
- group: start
  title: ''
  type: GettingStarted
  url: https://linty.xyz/agents.md
- group: commercial
  title: ''
  type: TermsOfService
  url: https://linty.xyz/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://linty.xyz/privacy
- group: agent
  title: ''
  type: llms.txt
  url: https://linty.xyz/llms.txt
- group: agent
  title: ''
  type: mcp
  url: https://linty.xyz/mcp
coverage:
  checked: '2026-11-17'
  detail: Linty provides a directory service without a public API specification.
  evidence:
  - status: 200
    url: https://linty.xyz/
  reason: not-a-software-company
  state: none
created: '2026-11-17'
description: Linty is a directory service that aggregates public facts about food, beverage and pet brands that sell wholesale directly. Operated by Sidestream AI, it provides brand details, application requirements, source citations, and dates, enabling retailers, distributors, wholesalers, and foodservice operators to discover and engage with brands efficiently. The platform also offers an MCP server for automated agents to access markdown and JSON twins of each brand page.
layout: provider
modified: '2026-11-17'
name: Linty
nav: Providers
network: true
overview: 'Linty is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Wholesale, Food Brands, Beverage Brands, Pet Food, and Directory.


  Linty''s developer surface includes getting-started guide and 9 more developer resources.'
random_paper: 16
score:
  band: minimal
  composite: 6.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.68
      facet: regulatory
      mean: 15.1
      score: 3.9
      weight: 0.15
    base: 8.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.36
  coverage:
    artifact_dirs: 7
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -3.5
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 5.8
    discoverability: 51.8
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.9
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Linty Domain Security
  slug: linty-xyz-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: linty-xyz
tags:
- Wholesale
- Food Brands
- Beverage Brands
- Pet Food
- Directory
website: https://linty.xyz/
---
