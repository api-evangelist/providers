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
- group: auth
  title: ''
  type: Security
  url: https://sympower.net/security/disclosure-policy
- group: auth
  href: https://artifacts.apis.io/sympower/well-known/sympower-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sympower-security.txt
- group: agent
  href: https://artifacts.apis.io/sympower/well-known/sympower-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sympower-well-known.yml
- group: other
  href: https://artifacts.apis.io/sympower/hosts/sympower-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/sympower-hosts.yml
- group: other
  href: https://artifacts.apis.io/sympower/vendors/sympower-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/sympower-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.sympower.net/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sympower.net/privacy-notice
- group: company
  title: ''
  type: Newsroom
  url: https://sympower.net/news
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/sympower
- group: auth
  href: https://artifacts.apis.io/sympower/security/sympower-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/sympower-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/sympower/security/sympower-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sympower-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sympower.net
coverage:
  checked: '2026-12-20'
  detail: All attempts to fetch OpenAPI specs from api.sympower.net returned 401 Unauthorized, and no documentation host was discovered.
  evidence:
  - status: 401
    url: https://api.sympower.net/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-18'
description: Sympower provides AI‑powered energy management solutions that help businesses optimise efficiency, maximise revenue and support grid balancing. Their platform enables demand‑response, battery‑storage and renewable integration, turning energy assets into flexible, tradable resources for a sustainable future.
image: https://sympower.net/hubfs/FI-Sympower.jpg
layout: provider
modified: '2026-12-18'
name: Sympower
nav: Providers
network: true
overview: Sympower is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Energy, Artificial Intelligence, Demand Response, Battery Storage, and Grid-Balancing.
random_paper: 22
score:
  band: emerging
  composite: 11.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.74
      facet: regulatory
      mean: 13.2
      score: 18.1
      weight: 0.15
    base: 10.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.64
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 14.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 60.7
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 18.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Sympower Domain Security
  slug: sympower-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Sympower Vulnerability Disclosure
  slug: sympower-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: sympower
tags:
- Energy
- Artificial Intelligence
- Demand Response
- Battery Storage
- Grid-Balancing
website: https://sympower.net
---
