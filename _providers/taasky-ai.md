---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
  score: 38.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://docs.taasky.ai
  baseurl_source: declared
  description: Taasky API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-26); not the provider's own document.
  name: Taasky API
  slug: taasky-ai-api
artifact_total: 5
common:
- group: design
  href: https://artifacts.apis.io/taasky-ai/rules/taasky-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/taasky-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/taasky-ai/vocabulary/taasky-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/taasky-ai-vocabulary.yml
- group: operate
  href: https://artifacts.apis.io/taasky-ai/changelog/taasky-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/taasky-ai-changelog.yml
- group: auth
  title: ''
  type: Security
  url: https://docs.taasky.ai/concepts/security#reporting-a-vulnerability
- group: auth
  href: https://artifacts.apis.io/taasky-ai/authentication/taasky-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/taasky-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/taasky-ai/conformance/taasky-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/taasky-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/taasky-ai/llms/taasky-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/taasky-ai-llms.txt
- group: other
  href: https://artifacts.apis.io/taasky-ai/a2a/taasky-ai-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/taasky-ai-a2a.yml
- group: auth
  href: https://artifacts.apis.io/taasky-ai/well-known/taasky-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/taasky-ai-security.txt
- group: agent
  href: https://artifacts.apis.io/taasky-ai/well-known/taasky-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/taasky-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/taasky-ai/hosts/taasky-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/taasky-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/taasky-ai/vendors/taasky-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/taasky-ai-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/taasky
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.taasky.ai/changelog
- group: docs
  title: ''
  type: APIReference
  url: https://docs.taasky.ai/reference/tools
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.taasky.ai/quickstart
- group: auth
  href: https://artifacts.apis.io/taasky-ai/security/taasky-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/taasky-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/taasky-ai/security/taasky-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/taasky-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://taasky.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.taasky.ai/
- group: operate
  title: ''
  type: Support
  url: https://taasky.ai/support/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://taasky.ai/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://taasky.ai/terms/
coverage:
  checked: '2026-11-26'
  detail: Documentation is public but no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contract was found.
  evidence:
  - status: 200
    url: https://docs.taasky.ai/reference/tools
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-26'
description: Taasky provides an MCP (Multi-Channel Protocol) server that enables AI agents to negotiate and settle details with any counterpart, whether another agent or a human via a browser. The platform facilitates scheduling, price agreement, and term confirmation, ensuring that nothing is finalized until both parties explicitly say yes. Launched in 2026, Taasky aims to streamline agent-to-agent interactions across a wide range of use‑cases, from booking services to coordinating personal tasks, while maintaining clear, auditable agreements.
image: https://taasky.ai/og/home.jpg
layout: provider
modified: '2026-11-26'
name: Taasky
nav: Providers
network: true
overview: 'Taasky is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, MCP, Scheduling, Negotiation, and Automation.


  The Taasky catalog on APIs.io includes 1 Spectral governance ruleset.


  Taasky''s developer surface includes changelog, authentication, API reference, getting-started guide, documentation, support, and 17 more developer resources.'
random_paper: 20
rules:
- authorship: generated
  effective_rule_count: 69
  extends:
  - spectral:oas
  name: Taasky API Rules
  rule_count: 28
  severity_counts:
    error: 26
    hint: 0
    info: 1
    warn: 1
  slug: taasky-ai-rules
score:
  band: thin
  composite: 32.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.21
      facet: regulatory
      mean: 15.1
      score: 29.8
      weight: 0.15
    base: 30.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.57
  coverage:
    artifact_dirs: 17
    catalog_earned: 42.8
    catalog_earned_first_party: 0.0
    catalog_gap: 72.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 13.5
    developer_ergonomics: 44.2
    discoverability: 83.9
    operational_transparency: 28.6
  previous_composite: 32.6
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Taasky Authentication
  slug: taasky-ai-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Taasky Domain Security
  slug: taasky-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Taasky Vulnerability Disclosure
  slug: taasky-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: taasky-ai
tags:
- Artificial Intelligence
- MCP
- Scheduling
- Negotiation
- Automation
website: https://taasky.ai/
---
