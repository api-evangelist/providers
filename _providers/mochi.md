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
api_count: 0
artifact_total: 1
common:
- group: operate
  href: https://artifacts.apis.io/mochi/changelog/mochi-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/mochi-changelog.yml
- group: agent
  href: https://artifacts.apis.io/mochi/llms/mochi-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mochi-llms.txt
- group: agent
  href: https://artifacts.apis.io/mochi/well-known/mochi-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mochi-well-known.yml
- group: other
  href: https://artifacts.apis.io/mochi/hosts/mochi-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/mochi-hosts.yml
- group: other
  href: https://artifacts.apis.io/mochi/vendors/mochi-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/mochi-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.mochi.tv/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.mochi.tv/privacy
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.mochi.tv/get-started/create-your-first-episode
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.mochi.tv/community-and-updates/whats-new
- group: docs
  title: ''
  type: Documentation
  url: https://docs.mochi.tv/
- group: auth
  href: https://artifacts.apis.io/mochi/security/mochi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mochi-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.mochi.tv/
coverage:
  checked: '2026-12-22'
  detail: Documentation is available at https://docs.mochi.tv but no OpenAPI/GraphQL/AsyncAPI spec was found.
  evidence:
  - status: 404
    url: https://api.mochi.tv/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-21'
description: Mochi is an online platform that lets users watch, discover, and create anime content. It offers a streaming service with personalized recommendations, community features, and tools for creators to produce their own series. The service includes a catalog of titles across genres such as Action, Romance, Fantasy, and Comedy, and provides mobile apps for iPhone and Android. Mochi aims to blend entertainment with user‑generated content, fostering a vibrant anime community.
image: https://www.mochi.tv/images/og_banner_mochi_tv_v3.png
layout: provider
modified: '2026-12-21'
name: Mochi
nav: Providers
network: true
overview: 'Mochi is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company.


  Mochi''s developer surface includes changelog, getting-started guide, documentation, and 9 more developer resources.'
random_paper: 8
score:
  band: emerging
  composite: 13.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 14.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.25
  coverage:
    artifact_dirs: 10
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 46.4
    operational_transparency: 14.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Mochi Domain Security
  slug: mochi-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: mochi
tags:
- Company
website: https://www.mochi.tv/
---
