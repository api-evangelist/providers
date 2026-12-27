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
    well_known_catalog: true
  schema_version: '0.2'
  score: 2.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Public website does not expose a machine‑readable API specification.
  name: Closerstillmedia API
  slug: closerstillmedia-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/closerstillmedia/llms/closerstillmedia-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/closerstillmedia-llms.txt
- group: agent
  href: https://artifacts.apis.io/closerstillmedia/well-known/closerstillmedia-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/closerstillmedia-well-known.yml
- group: other
  href: https://artifacts.apis.io/closerstillmedia/hosts/closerstillmedia-hosts.yml
  title: ''
  type: Hosts
  url: hosts/closerstillmedia-hosts.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.closerstillmedia.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.closerstillmedia.com/news
- group: auth
  href: https://artifacts.apis.io/closerstillmedia/security/closerstillmedia-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/closerstillmedia-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://closerstillmedia.com
coverage:
  checked: '2026-12-13'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable spec found on any discovered host.
  evidence:
  - status: 0
    url: https://api.closerstillmedia.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-13'
description: Closerstillmedia is a company that organizes and hosts B2B events across Business Technologies, Healthcare, and Future Transport sectors. They claim to run over 100 market-leading gatherings, connecting professionals and innovators. The company focuses on delivering high-quality event experiences, leveraging industry expertise and a network of partners to provide valuable insights and networking opportunities for attendees. Their services include event planning, marketing, sponsorship management, and post-event analytics, aiming to foster community and knowledge sharing among business leaders.
image: https://cdn.asp.events/CLIENT_CloserSt_D86EA381_5056_B739_5482D50A1A831DDD/sites/closerstill-media-corp/media/graphics/Social-Sharing-Image.png/fit-in/1200x630/filters:no_upscale()
layout: provider
modified: '2026-12-13'
name: Closerstillmedia
nav: Providers
network: true
overview: Closerstillmedia is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Event, B2B, Technology, Healthcare, and Transport.
random_paper: 32
score:
  band: minimal
  composite: 8.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.87
      facet: regulatory
      mean: 12.1
      score: 6.3
      weight: 0.15
    base: 9.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.51
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 76.8
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 6.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Closerstillmedia Domain Security
  slug: closerstillmedia-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: closerstillmedia
tags:
- Event
- B2B
- Technology
- Healthcare
- Transport
website: https://closerstillmedia.com
---
