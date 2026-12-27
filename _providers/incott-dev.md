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
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 0
  name: Carbon Universal Recovery Agentic Access
  operation_count: 9
  slug: incott-dev-agentic-access
  summary_line: 9 operations · 6 acting
api_count: 1
apis:
- description: VDB is Incott's Virtual Database providing read‑only access to recovery data.
  name: VDB
  slug: vdb
artifact_total: 4
common:
- group: agent
  href: https://artifacts.apis.io/incott-dev/agentic-access/incott-dev-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/incott-dev-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/incott-dev/rules/incott-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/incott-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/incott-dev/errors/incott-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/incott-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/incott-dev/conformance/incott-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/incott-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/incott-dev/llms/incott-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/incott-dev-llms.txt
- group: agent
  href: https://artifacts.apis.io/incott-dev/well-known/incott-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/incott-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/incott-dev/hosts/incott-dev-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/incott-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/incott-dev/vendors/incott-dev-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/incott-dev-vendors.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/joe-incotection/factory-a/releases
- group: auth
  href: https://artifacts.apis.io/incott-dev/security/incott-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/incott-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://incott.dev/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://incott.dev/developers/
created: '2026-12-24'
description: Carbon Universal Recovery provides read‑only disk recovery software for NTFS, macOS APFS, exFAT, FAT32, and RAW signatures. The solution offers a 3‑pane GUI, adaptive bad‑sector stepdown, and integrates local AI via Micro‑PAL C‑ABI. Available in trial, professional, and lifetime editions, it targets data preservation across multiple file systems with enterprise‑grade security.
layout: provider
modified: '2026-12-24'
name: Carbon Universal Recovery
nav: Providers
network: true
overview: 'Carbon Universal Recovery is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Data Recovery, Disk Utility, Filesystem, and AI Integration.


  The Carbon Universal Recovery catalog on APIs.io includes 1 Spectral governance ruleset.


  Carbon Universal Recovery''s developer surface includes changelog and 11 more developer resources.'
random_paper: 21
rules:
- authorship: generated
  effective_rule_count: 66
  extends:
  - spectral:oas
  name: Carbon Universal Recovery API Rules
  rule_count: 25
  severity_counts:
    error: 22
    hint: 0
    info: 2
    warn: 1
  slug: incott-dev-rules
score:
  band: emerging
  composite: 12.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.69
      facet: regulatory
      mean: 13.2
      score: 8.6
      weight: 0.15
    base: 12.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.17
  coverage:
    artifact_dirs: 14
    catalog_earned: 39.5
    catalog_earned_first_party: 0.0
    catalog_gap: 75.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 69.6
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: derived
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 8.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Carbon Universal Recovery Domain Security
  slug: incott-dev-domain-security
  summary_line: TLSv1.3
slug: incott-dev
tags:
- Company
- Data Recovery
- Disk Utility
- Filesystem
- AI Integration
website: https://incott.dev/
---
