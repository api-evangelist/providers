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
artifact_total: 2
common:
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.wien.gv.at/inhalt/datenschutz
- group: auth
  href: https://artifacts.apis.io/city-of-vienna/security/city-of-vienna-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/city-of-vienna-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/city-of-vienna/well-known/city-of-vienna-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/city-of-vienna-www-security.txt
- group: auth
  href: https://artifacts.apis.io/city-of-vienna/well-known/city-of-vienna-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/city-of-vienna-security.txt
- group: auth
  href: https://artifacts.apis.io/city-of-vienna/well-known/city-of-vienna-secure-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/city-of-vienna-secure-security.txt
- group: auth
  href: https://artifacts.apis.io/city-of-vienna/well-known/city-of-vienna-id-austria-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/city-of-vienna-id-austria-security.txt
- group: agent
  href: https://artifacts.apis.io/city-of-vienna/well-known/city-of-vienna-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/city-of-vienna-well-known.yml
- group: other
  href: https://artifacts.apis.io/city-of-vienna/hosts/city-of-vienna-hosts.yml
  title: ''
  type: Hosts
  url: hosts/city-of-vienna-hosts.yml
- group: auth
  href: https://artifacts.apis.io/city-of-vienna/security/city-of-vienna-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/city-of-vienna-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/city-of-vienna/security/city-of-vienna-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/city-of-vienna-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.wien.gv.at/kontakte/ma01/index.html
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://www.wien.gv.at/kontakte/ma01/index.html
  reason: no-developer-program
  state: none
created: '2026-10-23'
description: 'City of Vienna is a company surfaced via the API Evangelist harvest backlog (source: vc-portfolio) and added to the network as a stub for full-pipeline profiling.'
image: https://www.wien.gv.at/wienermelange/static/images/metawien.jpg
layout: provider
modified: '2026-10-23'
name: City of Vienna
nav: Providers
network: true
overview: City of Vienna is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company.
random_paper: 25
score:
  band: minimal
  composite: 7.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.29
      facet: regulatory
      mean: 15.1
      score: 17.0
      weight: 0.15
    base: 7.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.33
  coverage:
    artifact_dirs: 7
    catalog_earned: 17.0
    catalog_earned_first_party: 0.0
    catalog_gap: 98.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 41.1
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 7.3
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/city-of-vienna/city-of-vienna-2026-11-03T124233.png
security:
- kind: domain-security
  name: City of Vienna Domain Security
  slug: city-of-vienna-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
- kind: vulnerability-disclosure
  name: City of Vienna Vulnerability Disclosure
  slug: city-of-vienna-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: city-of-vienna
tags:
- Company
website: https://www.wien.gv.at/kontakte/ma01/index.html
---
