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
    agent_card: flavored
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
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
    protected_resource_metadata: documented
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 9.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Public streaming discovery API (no machine‑readable spec found)
  name: OTTASIA API
  slug: ottasia-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/ottasia-com/llms/ottasia-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ottasia-com-llms.txt
- group: other
  href: https://artifacts.apis.io/ottasia-com/a2a/ottasia-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/ottasia-com-a2a.yml
- group: agent
  href: https://artifacts.apis.io/ottasia-com/well-known/ottasia-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ottasia-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/ottasia-com/hosts/ottasia-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ottasia-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/ottasia-com/vendors/ottasia-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ottasia-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ottasia.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ottasia.com/privacy?country=US
- group: company
  title: ''
  type: Newsroom
  url: https://ottasia.com/press
- group: operate
  title: ''
  type: ChangeLog
  url: https://ottasia.com/whats-new/viu/uae
- group: company
  title: ''
  type: Blog
  url: https://ottasia.com/blog
- group: auth
  href: https://artifacts.apis.io/ottasia-com/security/ottasia-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ottasia-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ottasia.com/
created: '2026-11-20'
description: OTTASIA is a free, Asia‑first streaming‑discovery platform that helps users find where any movie or show is available across dozens of OTT services in over 30 countries. It aggregates data from sources like TMDB to provide searchable titles, covering 140+ streaming services and serving diaspora communities in the US, UK, Canada and Australia. The service is ad‑free, does not require an account, and aims to simplify the fragmented Asian streaming landscape.
image: https://ottasia.com/og-home.png
layout: provider
modified: '2026-11-20'
name: OTTASIA
nav: Providers
network: true
overview: 'OTTASIA is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Streaming, Discovery, Asia, Free, and Entertainment.


  OTTASIA''s developer surface includes changelog, engineering blog, and 10 more developer resources.'
random_paper: 1
score:
  band: emerging
  composite: 12.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 12.33
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.34
  coverage:
    artifact_dirs: 11
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 66.1
    operational_transparency: 14.3
  previous_composite: 12.3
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
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: OTTASIA Domain Security
  slug: ottasia-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ottasia-com
tags:
- Streaming
- Discovery
- Asia
- Free
- Entertainment
website: https://ottasia.com/
---
