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
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 26.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for resolving current-state DOI metadata and evaluating evidence gates.
  name: TOVREK Current-State Resolver
  slug: tovrek-current-state-resolver
- description: 'TOVREK Current-State Resolver .well-known API: 4 operations.'
  name: TOVREK Current-State Resolver .well-known API
  slug: tovrek-current-state-resolver-well-known-api
artifact_total: 5
common:
- group: design
  href: https://artifacts.apis.io/tovrek-com/rules/tovrek-com-rules.yml
  title: ''
  type: Spectral
  url: rules/tovrek-com-rules.yml
- group: operate
  href: https://artifacts.apis.io/tovrek-com/changelog/tovrek-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/tovrek-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/tovrek-com/conventions/tovrek-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/tovrek-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/tovrek-com/conventions/tovrek-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/tovrek-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/tovrek-com/errors/tovrek-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/tovrek-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/tovrek-com/conformance/tovrek-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tovrek-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/tovrek-com/llms/tovrek-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tovrek-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/tovrek-com/well-known/tovrek-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/tovrek-com-security.txt
- group: agent
  href: https://artifacts.apis.io/tovrek-com/well-known/tovrek-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/tovrek-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/tovrek-com/hosts/tovrek-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tovrek-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/tovrek-com/vendors/tovrek-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tovrek-com-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://tovrek.com/trust
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tovrek.com/legal/terms
- group: auth
  title: ''
  type: Security
  url: https://tovrek.com/security
- group: operate
  title: ''
  type: ChangeLog
  url: https://tovrek.com/changelog
- group: auth
  href: https://artifacts.apis.io/tovrek-com/security/tovrek-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/tovrek-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/tovrek-com/security/tovrek-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tovrek-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tovrek.com/
- group: docs
  title: ''
  type: Documentation
  url: https://tovrek.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://tovrek.com/.well-known/tovrek-openapi.json
- group: operate
  title: ''
  type: Support
  url: https://tovrek.com/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tovrek.com/legal/privacy
created: '2026-11-26'
description: TOVREK provides bounded evidence gates for autonomous workflows, enabling agents to make decision‑ready determinations based on technical‑standard DOI metadata, premise changes, and memory reliance metadata. The platform offers public MCP tools (FT01) and specialized evaluation endpoints (RecallTrust, PremiseCue) while exposing documentation, support, and privacy resources. It aims to prevent costly automated actions when evidence is missing, conflicting, or insufficient.
layout: provider
modified: '2026-11-26'
name: TOVREK
nav: Providers
network: true
overview: 'TOVREK publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including Current-State Resolver .well-known API, and 1 more. Tagged areas include Evidence Gates, Autonomous Systems, Decision Support, API Platform, and Security.


  The TOVREK catalog on APIs.io includes 1 Spectral governance ruleset.


  TOVREK''s developer surface includes changelog, documentation, API reference, support, and 18 more developer resources.'
random_paper: 31
rules:
- authorship: generated
  effective_rule_count: 76
  extends:
  - spectral:oas
  name: TOVREK API Rules
  rule_count: 35
  severity_counts:
    error: 33
    hint: 0
    info: 1
    warn: 1
  slug: tovrek-com-rules
score:
  band: thin
  composite: 33.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.4
      facet: regulatory
      mean: 15.1
      score: 31.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 31.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.69
  coverage:
    artifact_dirs: 15
    catalog_earned: 34.5
    catalog_earned_first_party: 0.0
    catalog_gap: 80.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 18.2
    contract_quality: 44.7
    developer_ergonomics: 18.6
    discoverability: 71.4
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 33.7
  provenance:
    conformance: derived
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 31.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: TOVREK Domain Security
  slug: tovrek-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: TOVREK Vulnerability Disclosure
  slug: tovrek-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: tovrek-com
tags:
- Evidence Gates
- Autonomous Systems
- Decision Support
- API Platform
- Security
website: https://tovrek.com/
---
