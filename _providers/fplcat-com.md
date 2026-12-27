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
  band: agent-ready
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 33.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'FPL Cat API as documented publicly: 1 operations. Contract generated from the documentation by API Evangelist (2026-11-08); not the provider''s own document.'
  name: FPL Cat API
  slug: fplcat-com-api
artifact_total: 3
common:
- group: other
  href: https://artifacts.apis.io/fplcat-com/capabilities/fplcat-com-capability-edges.yml
  title: FPL Cat Business Capability Map
  type: CapabilityMap
  url: capabilities/fplcat-com-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/fplcat-com/rules/fplcat-com-rules.yml
  title: ''
  type: Spectral
  url: rules/fplcat-com-rules.yml
- group: design
  href: https://artifacts.apis.io/fplcat-com/vocabulary/fplcat-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/fplcat-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/fplcat-com/conformance/fplcat-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/fplcat-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/fplcat-com/llms/fplcat-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fplcat-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/fplcat-com/well-known/fplcat-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fplcat-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/fplcat-com/hosts/fplcat-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fplcat-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/fplcat-com/vendors/fplcat-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fplcat-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://fplcat.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fplcat.com/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://fplcat.com/fpl-injuries/news
- group: other
  title: ''
  type: Leadership
  url: https://fplcat.com/fpl-team/426058/team
- group: start
  title: ''
  type: DeveloperPortal
  url: https://fplcat.com/developers
- group: company
  title: ''
  type: Blog
  url: https://fplcat.com/blog
- group: auth
  href: https://artifacts.apis.io/fplcat-com/security/fplcat-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fplcat-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fplcat.com/
created: '2026-11-08'
description: FPL Cat provides an AI‑powered assistant for Fantasy Premier League (FPL) enthusiasts. The site offers weekly tips, automated team planning, price‑change alerts, injury updates, and detailed dashboards that analyze fixture difficulty, player ownership, and value. Users can enter their FPL team ID to receive personalized recommendations and insights across gameweeks, helping them make data‑driven decisions to improve their fantasy football performance.
image: https://fplcat.com/opengraph-image?f6efcd35ce976731
layout: provider
modified: '2026-11-08'
name: FPL Cat
nav: Providers
network: true
overview: 'FPL Cat is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Fantasy Sports, Artificial Intelligence, Football, Data Analytics, and Community.


  The FPL Cat catalog on APIs.io includes 1 Spectral governance ruleset.


  FPL Cat''s developer surface includes engineering blog and 15 more developer resources.'
random_paper: 38
rules:
- authorship: generated
  effective_rule_count: 61
  extends:
  - spectral:oas
  name: FPL Cat API Rules
  rule_count: 20
  severity_counts:
    error: 18
    hint: 0
    info: 1
    warn: 1
  slug: fplcat-com-rules
score:
  band: emerging
  composite: 17.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.44
      facet: regulatory
      mean: 15.1
      score: 12.2
      weight: 0.15
    base: 17.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.39
  coverage:
    artifact_dirs: 17
    catalog_earned: 37.8
    catalog_earned_first_party: 0.0
    catalog_gap: 77.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 10.7
    developer_ergonomics: 11.6
    discoverability: 67.9
    operational_transparency: 0.0
  previous_composite: 17.4
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/fplcat-com/fplcat-com-2026-12-08T210634.png
security:
- kind: domain-security
  name: FPL Cat Domain Security
  slug: fplcat-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: fplcat-com
tags:
- Fantasy Sports
- Artificial Intelligence
- Football
- Data Analytics
- Community
website: https://fplcat.com/
---
