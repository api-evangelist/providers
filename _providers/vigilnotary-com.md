---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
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
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Vigil Agentic Access
  operation_count: 3
  slug: vigilnotary-com-agentic-access
  summary_line: 3 operations · 1 acting
api_count: 1
apis:
- baseURL: https://vigilnotary.com
  baseurl_source: declared
  description: The Agent API from Vigil, for agent.
  name: Vigil Agent API
  slug: vigilnotary-com-agent-api
artifact_total: 6
common:
- group: agent
  href: https://artifacts.apis.io/vigilnotary-com/agentic-access/vigilnotary-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/vigilnotary-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/vigilnotary-com/rules/vigilnotary-com-rules.yml
  title: ''
  type: Spectral
  url: rules/vigilnotary-com-rules.yml
- group: design
  href: https://artifacts.apis.io/vigilnotary-com/conventions/vigilnotary-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/vigilnotary-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/vigilnotary-com/conventions/vigilnotary-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/vigilnotary-com-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://vigilnotary.com/docs/terms.html
- group: design
  href: https://artifacts.apis.io/vigilnotary-com/errors/vigilnotary-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/vigilnotary-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/vigilnotary-com/conformance/vigilnotary-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/vigilnotary-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/vigilnotary-com/llms/vigilnotary-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/vigilnotary-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/vigilnotary-com/well-known/vigilnotary-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/vigilnotary-com-security.txt
- group: agent
  href: https://artifacts.apis.io/vigilnotary-com/well-known/vigilnotary-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/vigilnotary-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/vigilnotary-com/hosts/vigilnotary-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/vigilnotary-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://vigilnotary.com/docs/terms.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://vigilnotary.com/docs/privacy.html
- group: docs
  title: ''
  type: APIReference
  url: https://vigilnotary.com/docs/developers.html
- group: auth
  href: https://artifacts.apis.io/vigilnotary-com/authentication/vigilnotary-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/vigilnotary-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/vigilnotary-com/security/vigilnotary-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/vigilnotary-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/vigilnotary-com/security/vigilnotary-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vigilnotary-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://vigilnotary.com/
created: '2026-11-27'
description: Vigil provides a trust infrastructure for AI agents, offering control, evidence, and provenance through signed leases, tamper‑evident receipts, watchdogs, and encrypted journal storage. It enables developers to set boundaries, verify source claims, and manage agent actions with transparent, cryptographically signed records.
image: https://vigilnotary.com/og.png
layout: provider
modified: '2026-11-27'
name: Vigil
nav: Providers
network: true
overview: 'Vigil publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Agent API. Tagged areas include Artificial Intelligence, Trust, Security, Agents, and Infrastructure.


  The Vigil catalog on APIs.io includes 1 Spectral governance ruleset.


  Vigil''s developer surface includes API reference, authentication, and 16 more developer resources.'
random_paper: 12
rules:
- authorship: generated
  effective_rule_count: 78
  extends:
  - spectral:oas
  name: Vigil API Rules
  rule_count: 37
  severity_counts:
    error: 35
    hint: 0
    info: 1
    warn: 1
  slug: vigilnotary-com-rules
score:
  band: thin
  composite: 33.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.94
      facet: regulatory
      mean: 15.1
      score: 28.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 31.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.98
  coverage:
    artifact_dirs: 17
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 51.3
    developer_ergonomics: 18.6
    discoverability: 83.9
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 33.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Vigil Authentication
  slug: vigilnotary-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Vigil Domain Security
  slug: vigilnotary-com-domain-security
  summary_line: DMARC
- kind: vulnerability-disclosure
  name: Vigil Vulnerability Disclosure
  slug: vigilnotary-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: vigilnotary-com
tags:
- Artificial Intelligence
- Trust
- Security
- Agents
- Infrastructure
website: https://vigilnotary.com/
---
