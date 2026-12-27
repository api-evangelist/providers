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
  band: agent-ready
  dimensions:
    agent_card: conformant
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: deployed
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 29.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Read-only crypto news API providing top stories, search, and market digest.
  name: Moon Catcher Wire API
  slug: moon-catcher-wire-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/mooncatcherwire-com/llms/mooncatcherwire-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mooncatcherwire-com-llms.txt
- group: other
  href: https://artifacts.apis.io/mooncatcherwire-com/a2a/mooncatcherwire-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/mooncatcherwire-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/mooncatcherwire-com/well-known/mooncatcherwire-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mooncatcherwire-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/mooncatcherwire-com/hosts/mooncatcherwire-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mooncatcherwire-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/mooncatcherwire-com/vendors/mooncatcherwire-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mooncatcherwire-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mooncatcherwire.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mooncatcherwire.com/privacy/
- group: company
  title: ''
  type: Blog
  url: https://mooncatcherwire.com/blog/
- group: auth
  href: https://artifacts.apis.io/mooncatcherwire-com/security/mooncatcherwire-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mooncatcherwire-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mooncatcherwire.com/
coverage:
  checked: '2026-11-19'
  detail: API reference page returns 404 and no OpenAPI spec is published.
  evidence:
  - status: 404
    url: https://mooncatcherwire.com/api
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-19'
description: 'mooncatcherwire-com is a company surfaced via the API Evangelist harvest backlog (source: mcp-registry) and added to the network as a stub for full-pipeline profiling.'
image: https://www.mooncatcherwire.com/og.png
layout: provider
modified: '2026-11-19'
name: mooncatcherwire-com
nav: Providers
network: true
overview: 'mooncatcherwire-com is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company.


  mooncatcherwire-com''s developer surface includes engineering blog and 9 more developer resources.'
random_paper: 14
score:
  band: minimal
  composite: 9.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 15.1
      score: 16.3
      weight: 0.15
    base: 9.57
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.75
  coverage:
    artifact_dirs: 11
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 57.1
    operational_transparency: 0.0
  previous_composite: 9.8
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: mooncatcherwire-com Domain Security
  slug: mooncatcherwire-com-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: mooncatcherwire-com
tags:
- Company
website: https://mooncatcherwire.com/
---
