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
    agent_skills: documented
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
  score: 1.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Free public API providing statistical data via REST endpoints such as /api/v1/countries and /api/v1/indicators. No machine‑readable OpenAPI spec was found.
  name: PiSpace Open Data API
  slug: pispace-open-data-api
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/data-pispace-eu/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/data-pispace-eu/security/data-pispace-eu-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/data-pispace-eu-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/data-pispace-eu/llms/data-pispace-eu-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/data-pispace-eu-llms.txt
- group: auth
  href: https://artifacts.apis.io/data-pispace-eu/well-known/data-pispace-eu-tools-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/data-pispace-eu-tools-security.txt
- group: auth
  href: https://artifacts.apis.io/data-pispace-eu/well-known/data-pispace-eu-sky-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/data-pispace-eu-sky-security.txt
- group: auth
  href: https://artifacts.apis.io/data-pispace-eu/well-known/data-pispace-eu-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/data-pispace-eu-security.txt
- group: auth
  href: https://artifacts.apis.io/data-pispace-eu/well-known/data-pispace-eu-pispace-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/data-pispace-eu-pispace-security.txt
- group: auth
  href: https://artifacts.apis.io/data-pispace-eu/well-known/data-pispace-eu-maps-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/data-pispace-eu-maps-security.txt
- group: auth
  href: https://artifacts.apis.io/data-pispace-eu/well-known/data-pispace-eu-crypto-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/data-pispace-eu-crypto-security.txt
- group: auth
  href: https://artifacts.apis.io/data-pispace-eu/well-known/data-pispace-eu-costs-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/data-pispace-eu-costs-security.txt
- group: auth
  href: https://artifacts.apis.io/data-pispace-eu/well-known/data-pispace-eu-air-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/data-pispace-eu-air-security.txt
- group: agent
  href: https://artifacts.apis.io/data-pispace-eu/well-known/data-pispace-eu-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/data-pispace-eu-well-known.yml
- group: other
  href: https://artifacts.apis.io/data-pispace-eu/hosts/data-pispace-eu-hosts.yml
  title: ''
  type: Hosts
  url: hosts/data-pispace-eu-hosts.yml
- group: other
  href: https://artifacts.apis.io/data-pispace-eu/vendors/data-pispace-eu-vendors.yml
  title: ''
  type: Vendors
  url: vendors/data-pispace-eu-vendors.yml
- group: auth
  href: https://artifacts.apis.io/data-pispace-eu/security/data-pispace-eu-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/data-pispace-eu-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/data-pispace-eu/security/data-pispace-eu-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/data-pispace-eu-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://data.pispace.eu
- group: docs
  title: ''
  type: Documentation
  url: https://data.pispace.eu/developers
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://data.pispace.eu/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://data.pispace.eu/terms
- group: operate
  title: ''
  type: Contact
  url: https://data.pispace.eu/contact
coverage:
  checked: '2026-11-22'
  detail: The developer portal lists API endpoints but provides no OpenAPI or other machine‑readable contract.
  evidence:
  - status: 200
    url: https://data.pispace.eu/developers
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-22'
description: PiSpace Open Data provides free access to public statistics from official sources, offering charts, tables, and downloadable CSV/JSON data for over 314 measures across 217 countries. The platform aggregates data from 11 reputable sources such as the ECB, Eurostat, World Bank, and WHO, updating regularly without requiring accounts or subscriptions. Users can explore, compare, and download data for research, analysis, or personal use, all under the original source licences.
image: https://data.pispace.eu/og-image.png
layout: provider
modified: '2026-11-22'
name: PiSpace Data – Global Statistics Explorer
nav: Providers
network: true
overview: 'PiSpace Data – Global Statistics Explorer is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Data, Statistics, Open Data, and Public.


  PiSpace Data – Global Statistics Explorer''s developer surface includes documentation and 20 more developer resources.'
random_paper: 19
score:
  band: emerging
  composite: 17.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.11
      facet: regulatory
      mean: 13.3
      score: 20.7
      weight: 0.15
    base: 16.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.26
  coverage:
    artifact_dirs: 8
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 15.6
    discoverability: 83.9
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 17.3
  provenance:
    mcp: unknown
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 20.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: PiSpace Data – Global Statistics Explorer Domain Security
  slug: data-pispace-eu-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: PiSpace Data – Global Statistics Explorer Vulnerability Disclosure
  slug: data-pispace-eu-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: data-pispace-eu
tags:
- Company
- Data
- Statistics
- Open Data
- Public
website: https://data.pispace.eu
---
