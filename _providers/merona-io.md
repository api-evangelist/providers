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
    agent_card: flavored
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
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
  score: 4.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: merona Agentic Access
  operation_count: 5
  slug: merona-io-agentic-access
  summary_line: 5 operations · 1 acting
api_count: 1
apis:
- description: 'Free wash-aware trust tooling for agents: check a seller before you pay it. Provides trust scores, payTo‑integrity and on‑chain delivery evidence. Reads are free, no key or signup required.'
  name: merona API
  slug: merona-api
artifact_total: 5
common:
- group: agent
  href: https://artifacts.apis.io/merona-io/agentic-access/merona-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/merona-io-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/merona-io/rules/merona-io-rules.yml
  title: ''
  type: Spectral
  url: rules/merona-io-rules.yml
- group: auth
  title: ''
  type: Security
  url: https://github.com/jywy78kgrf-create/merona/blob/main/SECURITY.md
- group: design
  href: https://artifacts.apis.io/merona-io/errors/merona-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/merona-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/merona-io/conformance/merona-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/merona-io-conformance.yml
- group: other
  href: https://artifacts.apis.io/merona-io/a2a/merona-io-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/merona-io-a2a.yml
- group: auth
  href: https://artifacts.apis.io/merona-io/well-known/merona-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/merona-io-security.txt
- group: agent
  href: https://artifacts.apis.io/merona-io/well-known/merona-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/merona-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/merona-io/hosts/merona-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/merona-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/merona-io/vendors/merona-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/merona-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/merona-io/security/merona-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/merona-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/merona-io/security/merona-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/merona-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://merona.io/
- group: docs
  title: ''
  type: APIReference
  url: https://api.merona.io/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://merona.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://merona.io/privacy
- group: operate
  title: ''
  type: StatusPage
  url: https://merona.io/status
created: '2026-11-18'
description: Merona provides a free, open API that indexes public blockchain settlement activity across multiple chains, delivering trust scores, delivery evidence, and methodology‑derived verdicts. The service offers real‑time data without requiring accounts or API keys, and includes an MCP endpoint for agents. It aims to give agents transparent, verifiable information to assess settlement risks.
layout: provider
modified: '2026-11-18'
name: merona
nav: Providers
network: true
overview: 'merona is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Blockchain, Data, Trust, and Open Source.


  The merona catalog on APIs.io includes 1 Spectral governance ruleset.


  merona''s developer surface includes API reference and 16 more developer resources.'
random_paper: 23
rules:
- authorship: generated
  effective_rule_count: 70
  extends:
  - spectral:oas
  name: merona API Rules
  rule_count: 29
  severity_counts:
    error: 27
    hint: 0
    info: 1
    warn: 1
  slug: merona-io-rules
score:
  band: emerging
  composite: 18.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.71
      facet: regulatory
      mean: 15.1
      score: 26.5
      weight: 0.15
    base: 16.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.22
  coverage:
    artifact_dirs: 15
    catalog_earned: 34.5
    catalog_earned_first_party: 0.0
    catalog_gap: 80.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 64.3
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.2
  provenance:
    agentic_access: derived
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/merona-io/merona-io-2026-12-08T230825.png
security:
- kind: domain-security
  name: merona Domain Security
  slug: merona-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: merona Vulnerability Disclosure
  slug: merona-io-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: merona-io
tags:
- Blockchain
- Data
- Trust
- Open Source
website: https://merona.io/
---
