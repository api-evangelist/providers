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
- group: other
  href: https://artifacts.apis.io/spellbrush/hosts/spellbrush-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/spellbrush-hosts.yml
- group: other
  href: https://artifacts.apis.io/spellbrush/vendors/spellbrush-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/spellbrush-vendors.yml
- group: auth
  href: https://artifacts.apis.io/spellbrush/security/spellbrush-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/spellbrush-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://spellbrush.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/sizigi
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://spellbrush.com/privacy
- group: company
  title: ''
  type: Blog
  url: https://nijijourney.com/blog
- group: operate
  title: ''
  type: Support
  url: https://nijijourney.com/help-center
- group: company
  title: ''
  type: Careers
  url: https://spellbrush.com/careers
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://nijijourney.com/help-center/general-delete-account
coverage:
  checked: '2026-12-23'
  detail: Spellbrush's own site and its product sites (niji・journey, Waifu Labs, Arrowmancer, Cake Duel) are consumer apps and games with no developer docs, API reference or published contract, and its GitHub org sizigi holds research code and library forks only.
  evidence:
  - status: 200
    url: https://spellbrush.com
  - status: 200
    url: https://nijijourney.com/help-center
  - status: 404
    url: https://spellbrush.com/openapi.json
  - status: 404
    url: https://spellbrush.com/llms.txt
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: 'Spellbrush (Sizigi, Inc.) is a San Francisco and Tokyo generative AI and game studio focused on anime. It is the team behind niji・journey, an anime illustration model built together with Midjourney, and also makes Waifu Labs (AI anime portraits), the mobile tactics game Arrowmancer and the card game Cake Duel. Spellbrush does not run a public developer program: none of its products publishes an API, SDK, MCP server or machine-readable contract.'
image: https://spellbrush.com/card2.jpg
layout: provider
modified: '2026-12-23'
name: Spellbrush
nav: Providers
network: true
overview: 'Spellbrush is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Generative AI, Image Generation, and Anime.


  Spellbrush''s developer surface includes engineering blog, support, and 8 more developer resources.'
random_paper: 12
score:
  band: minimal
  composite: 7.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.03
      facet: regulatory
      mean: 17.9
      score: 11.0
      weight: 0.15
    base: 8.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.51
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 4.8
  provenance: null
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 11.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Spellbrush Domain Security
  slug: spellbrush-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: spellbrush
tags:
- Company
- Artificial Intelligence
- Generative AI
- Image Generation
- Anime
- Games
website: https://spellbrush.com
---
