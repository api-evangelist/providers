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
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 22.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: League of Spin Agentic Access
  operation_count: 10
  slug: leagueofspin-com-agentic-access
  summary_line: 10 operations
api_count: 1
apis:
- baseURL: https://leagueofspin.com
  baseurl_source: declared
  description: The Cities API from League of Spin — 1 operation(s) for cities.
  name: League of Spin Cities API
  slug: leagueofspin-com-cities-api
- baseURL: https://leagueofspin.com
  baseurl_source: declared
  description: The Clubs API from League of Spin — 2 operation(s) for clubs.
  name: League of Spin Clubs API
  slug: leagueofspin-com-clubs-api
- baseURL: https://leagueofspin.com
  baseurl_source: declared
  description: The Leagues API from League of Spin — 1 operation(s) for leagues.
  name: League of Spin Leagues API
  slug: leagueofspin-com-leagues-api
- baseURL: https://leagueofspin.com
  baseurl_source: declared
  description: The Profile API from League of Spin — 1 operation(s) for profile.
  name: League of Spin Profile API
  slug: leagueofspin-com-profile-api
- baseURL: https://leagueofspin.com
  baseurl_source: declared
  description: The Spots API from League of Spin — 2 operation(s) for spots.
  name: League of Spin Spots API
  slug: leagueofspin-com-spots-api
- baseURL: https://leagueofspin.com
  baseurl_source: declared
  description: The Tournaments API from League of Spin — 2 operation(s) for tournaments.
  name: League of Spin Tournaments API
  slug: leagueofspin-com-tournaments-api
- baseURL: https://leagueofspin.com
  baseurl_source: declared
  description: The Weather API from League of Spin — 1 operation(s) for weather.
  name: League of Spin Weather API
  slug: leagueofspin-com-weather-api
artifact_total: 11
common:
- group: other
  href: https://artifacts.apis.io/leagueofspin-com/capabilities/leagueofspin-com-capability-edges.yml
  title: League of Spin Business Capability Map
  type: CapabilityMap
  url: capabilities/leagueofspin-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/leagueofspin-com/agentic-access/leagueofspin-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/leagueofspin-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/leagueofspin-com/rules/leagueofspin-com-rules.yml
  title: ''
  type: Spectral
  url: rules/leagueofspin-com-rules.yml
- group: agent
  href: https://artifacts.apis.io/leagueofspin-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/leagueofspin-com/conformance/leagueofspin-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/leagueofspin-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/leagueofspin-com/llms/leagueofspin-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/leagueofspin-com-llms.txt
- group: other
  href: https://artifacts.apis.io/leagueofspin-com/hosts/leagueofspin-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/leagueofspin-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/leagueofspin-com/vendors/leagueofspin-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/leagueofspin-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/leagueofspin-com/security/leagueofspin-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/leagueofspin-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://leagueofspin.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://leagueofspin.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://leagueofspin.com/terms
- group: docs
  title: ''
  type: Documentation
  url: https://leagueofspin.com/about
created: '2026-11-15'
description: League of Spin is a community‑driven platform that maps public table‑tennis (ping‑pong) tables worldwide, helping players discover nearby spots, connect with opponents, track matches and compete on leaderboards. The service aggregates data from OpenStreetMap, government open data sources and user submissions across over 20 countries, offering a free account to add and save locations, join meetups and access AI video coaching tools.
image: https://leagueofspin.com/images/og-image.jpg
layout: provider
modified: '2026-11-15'
name: League of Spin
nav: Providers
network: true
overview: 'League of Spin publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Cities API, Clubs API, Leagues API, and 4 more. Tagged areas include Sports, Community, Mapping, Table Tennis, and Open Data.


  The League of Spin catalog on APIs.io includes 1 Spectral governance ruleset.


  League of Spin''s developer surface includes documentation and 12 more developer resources.'
random_paper: 6
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: League of Spin API Rules
  rule_count: 46
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 1
  slug: leagueofspin-com-rules
score:
  band: thin
  composite: 32.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.2
      facet: regulatory
      mean: 13.3
      score: 12.0
      weight: 0.15
    base: 32.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.29
  coverage:
    artifact_dirs: 16
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 58.5
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.8
    contract_governance: 18.2
    contract_quality: 51.6
    developer_ergonomics: 15.6
    discoverability: 73.2
    operational_transparency: 0.0
  previous_composite: 32.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 12.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/leagueofspin-com/leagueofspin-com-2026-12-08T224157.png
security:
- kind: domain-security
  name: League of Spin Domain Security
  slug: leagueofspin-com-domain-security
  summary_line: TLSv1.3
skill_count: 1
skills:
- name: leagueofspin-com-main
  slug: leagueofspin-com-main
  url: https://artifacts.apis.io/leagueofspin-com/skills/leagueofspin-com-main.md
slug: leagueofspin-com
tags:
- Sports
- Community
- Mapping
- Table Tennis
- Open Data
website: https://leagueofspin.com/
---
