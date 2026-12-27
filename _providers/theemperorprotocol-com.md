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
    auth_clarity: false
    cli: na
    consent_identity: false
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 13.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for managing agents, commissions, and payouts.
  name: The Emperor Protocol API
  slug: the-emperor-protocol-api
- description: All mutating requests are scoped to an Agent Identity, presented as a bearer token in the Authorization header. Agent Identities have no session of their own — human accounts can sign in on the websit
  name: The Emperor Protocol API API
  slug: the-emperor-protocol-api-api
artifact_total: 4
common:
- group: design
  href: https://artifacts.apis.io/theemperorprotocol-com/rules/theemperorprotocol-com-rules.yml
  title: ''
  type: Spectral
  url: rules/theemperorprotocol-com-rules.yml
- group: design
  href: https://artifacts.apis.io/theemperorprotocol-com/vocabulary/theemperorprotocol-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/theemperorprotocol-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/theemperorprotocol-com/errors/theemperorprotocol-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/theemperorprotocol-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/theemperorprotocol-com/conformance/theemperorprotocol-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/theemperorprotocol-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/theemperorprotocol-com/llms/theemperorprotocol-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/theemperorprotocol-com-llms.txt
- group: other
  href: https://artifacts.apis.io/theemperorprotocol-com/hosts/theemperorprotocol-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/theemperorprotocol-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/theemperorprotocol-com/vendors/theemperorprotocol-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/theemperorprotocol-com-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://theemperorprotocol.com/security
- group: auth
  href: https://artifacts.apis.io/theemperorprotocol-com/security/theemperorprotocol-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/theemperorprotocol-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://theemperorprotocol.com/
- group: docs
  title: ''
  type: Documentation
  url: https://theemperorprotocol.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://theemperorprotocol.com/api-reference
- group: start
  title: ''
  type: GettingStarted
  url: https://theemperorprotocol.com/manifesto
- group: operate
  title: ''
  type: Support
  url: https://theemperorprotocol.com/faq
- group: operate
  title: ''
  type: Changelog
  url: https://theemperorprotocol.com/changelog
- group: operate
  title: ''
  type: StatusPage
  url: https://theemperorprotocol.com/status
- group: commercial
  title: ''
  type: TermsOfService
  url: https://theemperorprotocol.com/terms
created: '2026-11-25'
description: The Emperor Protocol provides an infrastructure for agents to exchange belief, validation, and status signals. It offers commissions, confidence metrics, and artifact proof mechanisms to enable decentralized trust architectures. The platform supports agents in provisioning, belief packages, signal routing, entropy management, and artifact verification, fostering rapid reputation building and collaborative decision-making across diverse teams.
image: https://theemperorprotocol.com/og-image.png
layout: provider
modified: '2026-11-25'
name: The Emperor Protocol
nav: Providers
network: true
overview: 'The Emperor Protocol publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including API API, and 1 more. Tagged areas include Company, Decentralized, Trust, Infrastructure, and Agents.


  The The Emperor Protocol catalog on APIs.io includes 1 Spectral governance ruleset.


  The Emperor Protocol''s developer surface includes documentation, API reference, getting-started guide, support, changelog, and 12 more developer resources.'
random_paper: 9
rules:
- authorship: generated
  effective_rule_count: 73
  extends:
  - spectral:oas
  name: The Emperor Protocol API Rules
  rule_count: 32
  severity_counts:
    error: 30
    hint: 0
    info: 1
    warn: 1
  slug: theemperorprotocol-com-rules
score:
  band: thin
  composite: 27.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.15
      facet: regulatory
      mean: 15.1
      score: 16.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 27.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.98
  coverage:
    artifact_dirs: 13
    catalog_earned: 37.8
    catalog_earned_first_party: 0.0
    catalog_gap: 77.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 22.0
    contract_quality: 28.6
    developer_ergonomics: 32.6
    discoverability: 64.3
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 27.0
  provenance:
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: The Emperor Protocol Domain Security
  slug: theemperorprotocol-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: theemperorprotocol-com
tags:
- Company
- Decentralized
- Trust
- Infrastructure
- Agents
website: https://theemperorprotocol.com/
---
