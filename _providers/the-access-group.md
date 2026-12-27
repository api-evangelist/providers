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
  score: 10.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API reference for The Access Group's workforce management solutions as described on their website.
  name: Access Group API
  slug: access-group-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/the-access-group/llms/the-access-group-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/the-access-group-llms.txt
- group: agent
  href: https://artifacts.apis.io/the-access-group/well-known/the-access-group-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/the-access-group-well-known.yml
- group: other
  href: https://artifacts.apis.io/the-access-group/hosts/the-access-group-hosts.yml
  title: ''
  type: Hosts
  url: hosts/the-access-group-hosts.yml
- group: other
  href: https://artifacts.apis.io/the-access-group/vendors/the-access-group-vendors.yml
  title: ''
  type: Vendors
  url: vendors/the-access-group-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.theaccessgroup.com/en-us/about/news/
- group: auth
  href: https://artifacts.apis.io/the-access-group/security/the-access-group-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/the-access-group-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://theaccessgroup.com
created: '2026-12-14'
description: The Access Group provides AI‑powered business management software, including ERP, CRM, finance and accounting, construction, hospitality and manufacturing solutions. Its products are sold to organizations across industries such as construction, retail, hotels, manufacturing and warehousing, helping them connect operations and automate processes.
image: https://www.theaccessgroup.com/media/emqaqtdb/accessgroup.png?width=1200&height=630&v=1db4fc939acac40
layout: provider
modified: '2026-12-14'
name: The Access Group
nav: Providers
network: true
overview: The Access Group is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include ERP, CRM, Finance and Accounting, Construction Software, and Hospitality Software.
random_paper: 34
score:
  band: minimal
  composite: 5.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.02
      facet: regulatory
      mean: 15.1
      score: 8.3
      weight: 0.15
    base: 6.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.59
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 66.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 5.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: The Access Group Domain Security
  slug: the-access-group-domain-security
  summary_line: TLSv1.3 · DMARC
slug: the-access-group
tags:
- ERP
- CRM
- Finance and Accounting
- Construction Software
- Hospitality Software
- Manufacturing Software
- Inventory
website: https://theaccessgroup.com
---
