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
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 21.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/wondery/llms/wondery-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/wondery-llms.txt
- group: agent
  href: https://artifacts.apis.io/wondery/well-known/wondery-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/wondery-well-known.yml
- group: other
  href: https://artifacts.apis.io/wondery/hosts/wondery-hosts.yml
  title: ''
  type: Hosts
  url: hosts/wondery-hosts.yml
- group: other
  href: https://artifacts.apis.io/wondery/vendors/wondery-vendors.yml
  title: ''
  type: Vendors
  url: vendors/wondery-vendors.yml
- group: auth
  href: https://artifacts.apis.io/wondery/security/wondery-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/wondery-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://wondery.com
coverage:
  checked: '2026-12-18'
  detail: Wondery provides podcast content and has no public API documentation.
  evidence:
  - status: 200
    url: https://wondery.com
  reason: not-a-software-company
  state: none
created: '2026-12-17'
description: Wondery is a leading podcast network and media company that creates, produces, and distributes original audio storytelling. Founded in 2016, Wonder Wondery has built a portfolio of popular shows featuring high-profile talent and compelling narratives across genres such as true crime, culture, and sports. The company leverages its own distribution platform and partnerships with major streaming services to reach a global audience, offering advertisers and sponsors innovative audio advertising solutions. Wondery’s mission is to inspire listeners through immersive storytelling while driving growth for creators and partners.
layout: provider
modified: '2026-12-17'
name: Wondery
nav: Providers
network: true
overview: Wondery is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Podcasts, Media, Audio, and Storytelling.
random_paper: 16
score:
  band: minimal
  composite: 5.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.93
      facet: regulatory
      mean: 15.1
      score: 8.9
      weight: 0.15
    base: 6.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.32
  coverage:
    artifact_dirs: 7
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
    developer_ergonomics: 0.0
    discoverability: 62.5
    operational_transparency: 0.0
  previous_composite: 5.3
  provenance: null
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
  name: Wondery Domain Security
  slug: wondery-domain-security
  summary_line: TLSv1.3 · DMARC
slug: wondery
tags:
- Company
- Podcasts
- Media
- Audio
- Storytelling
website: https://wondery.com
---
