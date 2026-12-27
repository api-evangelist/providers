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
  href: https://artifacts.apis.io/stungevents-com/llms/stungevents-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/stungevents-com-llms.txt
- group: other
  href: https://artifacts.apis.io/stungevents-com/hosts/stungevents-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/stungevents-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/stungevents-com/vendors/stungevents-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/stungevents-com-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://svents.com/news
- group: auth
  href: https://artifacts.apis.io/stungevents-com/security/stungevents-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/stungevents-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://svents.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://svents.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://svents.com/terms
coverage:
  checked: '2026-11-26'
  detail: The provider's website provides no developer documentation or API reference pages.
  evidence:
  - status: 200
    url: https://svents.com/
  reason: no-developer-program
  state: none
created: '2026-11-25'
description: Svents is an entertainment publication providing live‑event listings across 294 cities. It replaces the former StungEvents platform and is operated by Chronic Internet LLC, founded by Steve Monas in 2019. The site aggregates event data, offers news, artist and venue information, and links to ticket sellers, while disclosing affiliate relationships. It does not sell tickets directly.
image: https://svents.com/og/svents-share.e63dce14.png
layout: provider
modified: '2026-11-25'
name: Svents
nav: Providers
network: true
overview: Svents is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Entertainment, Event, Publication, Live Data, and Media.
random_paper: 26
score:
  band: minimal
  composite: 8.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 9.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.45
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 57.1
    operational_transparency: 0.0
  previous_composite: 8.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Svents Domain Security
  slug: stungevents-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: stungevents-com
tags:
- Entertainment
- Event
- Publication
- Live Data
- Media
website: https://svents.com/
---
