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
- description: API documentation for iscabox.com providing AI assistant tools.
  name: iscabox API
  slug: api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/iscabox-com/llms/iscabox-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/iscabox-com-llms.txt
- group: other
  href: https://artifacts.apis.io/iscabox-com/hosts/iscabox-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/iscabox-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/iscabox-com/vendors/iscabox-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/iscabox-com-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://www.iscabox.com/docs
- group: company
  title: ''
  type: Blog
  url: https://www.iscabox.com/blog
- group: auth
  href: https://artifacts.apis.io/iscabox-com/security/iscabox-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/iscabox-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://iscabox.com/
coverage:
  checked: '2026-11-12'
  detail: Documentation pages exist but no OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found.
  evidence:
  - status: 200
    url: https://www.iscabox.com/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-12'
description: 'iscabox-com is a company surfaced via the API Evangelist harvest backlog (source: mcp-registry) and added to the network as a stub for full-pipeline profiling.'
image: https://www.iscabox.com/images/brand/og-pescaria.jpg
layout: provider
modified: '2026-11-12'
name: iscabox
nav: Providers
network: true
overview: 'iscabox is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company.


  iscabox''s developer surface includes documentation, engineering blog, and 5 more developer resources.'
random_paper: 29
score:
  band: minimal
  composite: 5.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 6.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.19
  coverage:
    artifact_dirs: 8
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 46.4
    operational_transparency: 0.0
  previous_composite: 5.2
  provenance: null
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
screenshot: https://apis.io/screenshots/iscabox-com/iscabox-com-2026-12-08T221333.png
security:
- kind: domain-security
  name: iscabox Domain Security
  slug: iscabox-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: iscabox-com
tags:
- Company
website: https://iscabox.com/
---
