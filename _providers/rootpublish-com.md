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
- description: RootPublish provides publishing and growth tools; documentation is hosted at growth1tag.com.
  name: RootPublish API
  slug: rootpublish-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/rootpublish-com/llms/rootpublish-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/rootpublish-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/rootpublish-com/well-known/rootpublish-com-growth1tag-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/rootpublish-com-growth1tag-security.txt
- group: agent
  href: https://artifacts.apis.io/rootpublish-com/well-known/rootpublish-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/rootpublish-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/rootpublish-com/hosts/rootpublish-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/rootpublish-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/rootpublish-com/vendors/rootpublish-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/rootpublish-com-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://growth1tag.com/login
- group: docs
  title: ''
  type: Documentation
  url: https://growth1tag.com/guides/gtm
- group: auth
  href: https://artifacts.apis.io/rootpublish-com/security/rootpublish-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rootpublish-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://rootpublish.com/
coverage:
  checked: '2026-11-23'
  detail: Documentation is served as JavaScript-rendered pages, preventing machine‑readable contract discovery.
  evidence:
  - status: 200
    url: https://growth1tag.com/guides/gtm
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-23'
description: 'rootpublish-com is a company surfaced via the API Evangelist harvest backlog (source: mcp-registry) and added to the network as a stub for full-pipeline profiling.'
image: https://growth1tag.com/growth1tag-share-v1.png
layout: provider
modified: '2026-11-23'
name: rootpublish-com
nav: Providers
network: true
overview: 'rootpublish-com is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company.


  rootpublish-com''s developer surface includes documentation and 8 more developer resources.'
random_paper: 15
score:
  band: minimal
  composite: 10.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.93
      facet: regulatory
      mean: 15.1
      score: 8.9
      weight: 0.15
    base: 10.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.0
  coverage:
    artifact_dirs: 7
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 57.1
    operational_transparency: 9.5
  previous_composite: 10.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: rootpublish-com Domain Security
  slug: rootpublish-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: rootpublish-com
tags:
- Company
website: https://rootpublish.com/
---
