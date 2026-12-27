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
  href: https://artifacts.apis.io/flolive/llms/flolive-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/flolive-llms.txt
- group: other
  href: https://artifacts.apis.io/flolive/hosts/flolive-hosts.yml
  title: ''
  type: Hosts
  url: hosts/flolive-hosts.yml
- group: other
  href: https://artifacts.apis.io/flolive/vendors/flolive-vendors.yml
  title: ''
  type: Vendors
  url: vendors/flolive-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://www.flolive.tv/login
- group: auth
  href: https://artifacts.apis.io/flolive/security/flolive-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/flolive-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.flolive.tv
- group: operate
  title: ''
  type: Support
  url: https://support.flosports.tv/s/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.flosports.tv/privacy-policy/
coverage:
  checked: '2026-12-01'
  detail: The provider's documentation pages are HTML without any published OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL specifications.
  evidence:
  - status: 200
    url: https://www.flolive.tv
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-01'
description: FloSports (operating as FloLive) is a digital sports media platform that streams live and on‑demand sports events, provides news, articles, rankings and team information across a wide range of sports including cricket, lacrosse, wrestling, and more. The service offers subscription options, a fan community, and integrates with partner platforms to deliver real‑time scores and highlights for fans worldwide.
image: https://d6fm3yzmawlcs.cloudfront.net/ogImages/FloLive-1920x1080.jpg
layout: provider
modified: '2026-12-01'
name: FloSports
nav: Providers
network: true
overview: 'FloSports is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Sports, Streaming, Media, Live Events, and Community.


  FloSports'' developer surface includes support and 7 more developer resources.'
random_paper: 33
score:
  band: minimal
  composite: 5.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 7.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.73
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 10.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 5.7
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/flolive/flolive-2026-12-08T205959.png
security:
- kind: domain-security
  name: FloSports Domain Security
  slug: flolive-domain-security
  summary_line: TLSv1.3 · HSTS
slug: flolive
tags:
- Sports
- Streaming
- Media
- Live Events
- Community
website: https://www.flolive.tv
---
