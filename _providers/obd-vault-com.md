---
access_model:
  confidence: low
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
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
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/obd-vault-com/well-known/obd-vault-com-bahdanhal-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/obd-vault-com-bahdanhal-security.txt
- group: operate
  href: https://artifacts.apis.io/obd-vault-com/changelog/obd-vault-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/obd-vault-com-changelog.yml
- group: auth
  title: ''
  type: Security
  url: https://bahdanhal.pl/services
- group: auth
  href: https://artifacts.apis.io/obd-vault-com/well-known/obd-vault-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/obd-vault-com-security.txt
- group: auth
  href: https://artifacts.apis.io/obd-vault-com/well-known/obd-vault-com-mcp-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/obd-vault-com-mcp-security.txt
- group: auth
  href: https://artifacts.apis.io/obd-vault-com/well-known/obd-vault-com-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/obd-vault-com-api-security.txt
- group: agent
  href: https://artifacts.apis.io/obd-vault-com/well-known/obd-vault-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/obd-vault-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/obd-vault-com/hosts/obd-vault-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/obd-vault-com-hosts.yml
- group: operate
  title: ''
  type: Support
  url: https://obd-vault.com/support
- group: company
  title: ''
  type: Newsroom
  url: https://obd-vault.com/news/1.4
- group: operate
  title: ''
  type: ChangeLog
  url: https://obd-vault.com/changelog
- group: auth
  href: https://artifacts.apis.io/obd-vault-com/security/obd-vault-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/obd-vault-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/obd-vault-com/security/obd-vault-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/obd-vault-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://obd-vault.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://obd-vault.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://obd-vault.com/terms
coverage:
  checked: '2026-11-20'
  detail: No public API documentation or machine‑readable contract was found on obd-vault.com.
  evidence:
  - status: 200
    url: https://obd-vault.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-20'
description: OBD Vault provides a mobile app for iPhone and Android that connects to an OBD‑II adapter (ELM327) to read fault codes, live sensor data and trip history. The app offers free offline diagnostics and an optional paid cloud sync that lets users connect their vehicle data to an AI assistant via the Model Context Protocol (MCP). No account is required for basic features, and the service emphasizes privacy and encrypted connections.
image: https://obd-vault.com/assets/og/og-en.jpg?v=3
layout: provider
modified: '2026-11-20'
name: OBD Vault
nav: Providers
network: true
overview: 'OBD Vault is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Automotive, Diagnostics, Mobile App, and OBD-II.


  OBD Vault''s developer surface includes changelog, support, and 14 more developer resources.'
random_paper: 34
score:
  band: emerging
  composite: 15.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.68
      facet: regulatory
      mean: 15.1
      score: 26.3
      weight: 0.15
    base: 13.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.18
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 60.7
    operational_transparency: 23.8
  previous_composite: 15.2
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: OBD Vault Domain Security
  slug: obd-vault-com-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: OBD Vault Vulnerability Disclosure
  slug: obd-vault-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: obd-vault-com
tags:
- Company
- Automotive
- Diagnostics
- Mobile App
- OBD-II
website: https://obd-vault.com/
---
