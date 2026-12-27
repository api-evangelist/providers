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
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for Veles platform as described in the documentation
  name: Veles API
  slug: veles-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/getveles-com/vendors/getveles-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/getveles-com-vendors.yml
- group: agent
  href: https://artifacts.apis.io/getveles-com/llms/getveles-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/getveles-com-llms.txt
- group: other
  href: https://artifacts.apis.io/getveles-com/a2a/getveles-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/getveles-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/getveles-com/well-known/getveles-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/getveles-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/getveles-com/hosts/getveles-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/getveles-com-hosts.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.getveles.com/get-started/quickstart/quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://docs.getveles.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.getveles.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/getveles-com/security/getveles-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/getveles-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://getveles.com/
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.getveles.com/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.getveles.com/.well-known/skills/index.json
created: '2026-11-10'
description: 'getveles-com is a company surfaced via the API Evangelist harvest backlog (source: mcp-registry) and added to the network as a stub for full-pipeline profiling.'
layout: provider
modified: '2026-11-10'
name: getveles-com
nav: Providers
network: true
overview: 'getveles-com is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company.


  getveles-com''s developer surface includes getting-started guide, documentation, API reference, and 9 more developer resources.'
random_paper: 27
score:
  band: minimal
  composite: 10.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 11.13
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.37
  coverage:
    artifact_dirs: 8
    catalog_earned: 20.0
    catalog_earned_first_party: 0.0
    catalog_gap: 95.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 34.2
    discoverability: 42.9
    operational_transparency: 0.0
  previous_composite: 10.4
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/getveles-com/getveles-com-2026-12-08T212240.png
security:
- kind: domain-security
  name: getveles-com Domain Security
  slug: getveles-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: getveles-com
tags:
- Company
website: https://getveles.com/
---
