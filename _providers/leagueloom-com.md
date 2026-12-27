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
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Provides AI-powered access to fantasy league data from ESPN, Sleeper, and Fantrax via a free connector.
  name: League Loom API
  slug: league-loom-api
artifact_total: 3
common:
- group: auth
  title: ''
  type: Security
  url: https://leagueloom.com/terms
- group: agent
  href: https://artifacts.apis.io/leagueloom-com/llms/leagueloom-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/leagueloom-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/leagueloom-com/well-known/leagueloom-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/leagueloom-com-security.txt
- group: agent
  href: https://artifacts.apis.io/leagueloom-com/well-known/leagueloom-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/leagueloom-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/leagueloom-com/hosts/leagueloom-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/leagueloom-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/leagueloom-com/vendors/leagueloom-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/leagueloom-com-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://leagueloom.com/press
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/cmtemkin
- group: auth
  href: https://artifacts.apis.io/leagueloom-com/security/leagueloom-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/leagueloom-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/leagueloom-com/security/leagueloom-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/leagueloom-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://leagueloom.com/
- group: operate
  title: ''
  type: Support
  url: https://leagueloom.com/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://leagueloom.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://leagueloom.com/terms
- group: operate
  title: ''
  type: ReleaseNotes
  url: https://leagueloom.com/changelog
- group: company
  title: ''
  type: About
  url: https://leagueloom.com/about
coverage:
  checked: '2026-11-15'
  detail: The provider's site has no public developer documentation or API specification; the /docs page returns 404.
  evidence:
  - status: 404
    url: https://leagueloom.com/docs
  reason: no-developer-program
  state: none
created: '2026-11-15'
description: League Loom provides a free AI connector for fantasy sports, integrating live ESPN, Sleeper, and Fantrax league data into AI tools like Claude, ChatGPT, and Meta Muse. Users can ask about rosters, waivers, matchups, standings, drafts, and lineup decisions in natural language, enabling AI assistants to give up‑to‑date, personalized sports insights without manual data entry.
image: https://leagueloom.com/og/home.jpg?v=7b9b592b8588
layout: provider
modified: '2026-11-15'
name: League Loom
nav: Providers
network: true
overview: 'League Loom is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Fantasy Sports, Connector, and Free.


  League Loom''s developer surface includes support, release notes, and 14 more developer resources.'
random_paper: 30
score:
  band: emerging
  composite: 17.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.73
      facet: regulatory
      mean: 15.1
      score: 26.6
      weight: 0.15
    base: 15.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.46
  coverage:
    artifact_dirs: 12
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
    developer_ergonomics: 4.7
    discoverability: 76.8
    operational_transparency: 28.6
  previous_composite: 17.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/leagueloom-com/leagueloom-com-2026-12-08T224152.png
security:
- kind: domain-security
  name: League Loom Domain Security
  slug: leagueloom-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: League Loom Vulnerability Disclosure
  slug: leagueloom-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: leagueloom-com
tags:
- Company
- Artificial Intelligence
- Fantasy Sports
- Connector
- Free
website: https://leagueloom.com/
---
