---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: deployed
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: full
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 56.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: Stunt Double Agentic Access
  operation_count: 21
  slug: stuntdouble-io-agentic-access
  summary_line: 21 operations · 4 acting
api_count: 1
apis:
- baseURL: https://www.stuntdouble.io
  baseurl_source: declared
  description: The public docs agent, over the A2A protocol.
  name: Stunt Double A2a API
  slug: stuntdouble-io-a2a-api
- baseURL: https://www.stuntdouble.io
  baseurl_source: declared
  description: OAuth 2.1 discovery.
  name: Stunt Double Auth API
  slug: stuntdouble-io-auth-api
- baseURL: https://www.stuntdouble.io
  baseurl_source: declared
  description: The macOS desktop app.
  name: Stunt Double Desktop API
  slug: stuntdouble-io-desktop-api
- baseURL: https://www.stuntdouble.io
  baseurl_source: declared
  description: Machine-readable descriptions of Stunt Double for agents.
  name: Stunt Double Discovery API
  slug: stuntdouble-io-discovery-api
- baseURL: https://www.stuntdouble.io
  baseurl_source: declared
  description: 'The Model Context Protocol servers: the product server that controls a workspace (OAuth), and the public docs server (no sign-in).'
  name: Stunt Double MCP API
  slug: stuntdouble-io-mcp-api
- baseURL: https://www.stuntdouble.io
  baseurl_source: declared
  description: Service health.
  name: Stunt Double Status API
  slug: stuntdouble-io-status-api
artifact_total: 15
common:
- group: other
  href: https://artifacts.apis.io/stuntdouble-io/capabilities/stuntdouble-io-capability-edges.yml
  title: Stunt Double Business Capability Map
  type: CapabilityMap
  url: capabilities/stuntdouble-io-capability-edges.yml
- group: auth
  href: https://artifacts.apis.io/stuntdouble-io/well-known/stuntdouble-io-stuntdouble-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/stuntdouble-io-stuntdouble-security.txt
- group: agent
  href: https://artifacts.apis.io/stuntdouble-io/agentic-access/stuntdouble-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/stuntdouble-io-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/stuntdouble-io/plans/stuntdouble-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/stuntdouble-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/stuntdouble-io/rules/stuntdouble-io-rules.yml
  title: ''
  type: Spectral
  url: rules/stuntdouble-io-rules.yml
- group: design
  href: https://artifacts.apis.io/stuntdouble-io/json-ld/stuntdouble-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/stuntdouble-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/stuntdouble-io/vocabulary/stuntdouble-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/stuntdouble-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/stuntdouble-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/stuntdouble-io/data-model/stuntdouble-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/stuntdouble-io-data-model.yml
- group: auth
  href: https://artifacts.apis.io/stuntdouble-io/authentication/stuntdouble-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/stuntdouble-io-authentication.yml
- group: operate
  href: https://artifacts.apis.io/stuntdouble-io/lifecycle/stuntdouble-io-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/stuntdouble-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/stuntdouble-io/lifecycle/stuntdouble-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/stuntdouble-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/stuntdouble-io/errors/stuntdouble-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/stuntdouble-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/stuntdouble-io/conformance/stuntdouble-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/stuntdouble-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/stuntdouble-io/llms/stuntdouble-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/stuntdouble-io-llms.txt
- group: other
  href: https://artifacts.apis.io/stuntdouble-io/a2a/stuntdouble-io-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/stuntdouble-io-a2a.yml
- group: auth
  href: https://artifacts.apis.io/stuntdouble-io/well-known/stuntdouble-io-www-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/stuntdouble-io-www-security.txt
- group: auth
  href: https://artifacts.apis.io/stuntdouble-io/well-known/stuntdouble-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/stuntdouble-io-security.txt
- group: agent
  href: https://artifacts.apis.io/stuntdouble-io/well-known/stuntdouble-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/stuntdouble-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/stuntdouble-io/hosts/stuntdouble-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/stuntdouble-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/stuntdouble-io/vendors/stuntdouble-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/stuntdouble-io-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://www.stuntdouble.io/security
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.stuntdouble.io/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://www.stuntdouble.io/use-cases/onboarding-testing
- group: docs
  title: ''
  type: Documentation
  url: https://docs.stuntdouble.io/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.stuntdouble.io\\\
- group: docs
  title: ''
  type: APIReference
  url: https://www.stuntdouble.io/llms.txt
- group: auth
  href: https://artifacts.apis.io/stuntdouble-io/scopes/stuntdouble-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/stuntdouble-io-scopes.yml
- group: auth
  href: https://artifacts.apis.io/stuntdouble-io/security/stuntdouble-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/stuntdouble-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/stuntdouble-io/security/stuntdouble-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/stuntdouble-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://stuntdouble.io/
created: '2026-11-25'
description: Stunt Double provides AI‑augmented product testing and user research platforms that let teams simulate real users, run synthetic research, and integrate insights directly into workflows like Slack, Linear, GitHub, and Figma. The service offers a studio for scenario creation, topology mapping, and automated interview checklists, helping companies improve UX and reduce friction across AI‑driven applications. It also supplies a public API for developers to embed testing capabilities into their products.
image: https://www.stuntdouble.io/opengraph-image?e039107f2efb850e
jsonld:
- class_count: 9
  name: Stuntdouble Io Context
  property_count: 25
  slug: stuntdouble-io-context
layout: provider
modified: '2026-11-25'
name: Stunt Double
nav: Providers
network: true
overview: 'Stunt Double publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including A2a API, Auth API, Desktop API, and 3 more. Tagged areas include Product Testing, User Research, AI Actors, Design Tools, and Integration.


  The Stunt Double catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Stunt Double''s developer surface includes authentication, changelog, getting-started guide, documentation, API reference, and 26 more developer resources.'
plans:
- name: Stunt Double Plans Pricing
  plan_count: 6
  slug: stuntdouble-io-plans-pricing
random_paper: 30
rules:
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: Stunt Double API Rules
  rule_count: 66
  severity_counts:
    error: 59
    hint: 0
    info: 2
    warn: 5
  slug: stuntdouble-io-rules
scopes:
- name: Stunt Double Scopes
  scope_count: 3
  slug: stuntdouble-io-scopes
  summary_line: 3 scopes · authorizationCode
score:
  band: developing
  composite: 47.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.99
      facet: regulatory
      mean: 15.1
      score: 35.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 45.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.57
  coverage:
    artifact_dirs: 26
    catalog_earned: 60.8
    catalog_earned_first_party: 12.0
    catalog_gap: 54.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 22.0
    contract_quality: 63.6
    developer_ergonomics: 50.6
    discoverability: 75.0
    operational_transparency: 31.0
  previous_composite: 47.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: unknown
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Stunt Double Authentication
  slug: stuntdouble-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Stunt Double Domain Security
  slug: stuntdouble-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Stunt Double Vulnerability Disclosure
  slug: stuntdouble-io-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: stuntdouble-io-mcp-handshake-and-call
  slug: stuntdouble-io-mcp-handshake-and-call
  url: https://artifacts.apis.io/stuntdouble-io/skills/stuntdouble-io-mcp-handshake-and-call.md
slug: stuntdouble-io
tags:
- Product Testing
- User Research
- AI Actors
- Design Tools
- Integration
website: https://stuntdouble.io/
---
