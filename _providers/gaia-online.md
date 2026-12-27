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
  href: https://artifacts.apis.io/gaia-online/llms/gaia-online-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gaia-online-llms.txt
- group: other
  href: https://artifacts.apis.io/gaia-online/hosts/gaia-online-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gaia-online-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.gaiaonline.com/info/legal/tos
- group: start
  title: ''
  type: SignUp
  url: https://www.gaiaonline.com/register/?v=c&_gaia_t_=4950
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.gaiaonline.com/info/legal/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://www.gaiaonline.com/newsroom/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/forgeglobal
- group: auth
  href: https://artifacts.apis.io/gaia-online/security/gaia-online-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gaia-online-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.gaiaonline.com/gaiaevent/blackfriday/
coverage:
  checked: '2026-12-02'
  detail: Gaia Online homepage redirects and serves HTML with no machine‑readable API spec.
  evidence:
  - status: 302
    url: https://www.gaiaonline.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-02'
description: Gaia Online is a long‑standing virtual community and social gaming platform where users create avatars, explore forums, play games, and trade virtual items. Founded in 2003, it offers a rich set of features including avatar customization, forums, guilds, a marketplace, and seasonal events, engaging millions of members worldwide.
layout: provider
modified: '2026-12-02'
name: Gaia Online
nav: Providers
network: true
overview: 'Gaia Online is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Social, Gaming, Community, and Virtual World.


  Gaia Online''s developer surface includes signup flow and 8 more developer resources.'
random_paper: 12
score:
  band: minimal
  composite: 10.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 11.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.7
  coverage:
    artifact_dirs: 9
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 53.6
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.7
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
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gaia-online/gaia-online-2026-12-08T211238.png
security:
- kind: domain-security
  name: Gaia Online Domain Security
  slug: gaia-online-domain-security
  summary_line: TLSv1.2 · DMARC
slug: gaia-online
tags:
- Company
- Social
- Gaming
- Community
- Virtual World
website: https://www.gaiaonline.com/gaiaevent/blackfriday/
---
