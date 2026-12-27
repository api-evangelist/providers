---
access_model:
  confidence: medium
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 44.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 20
  human_in_the_loop: 0
  name: ish Agentic Access
  operation_count: 38
  slug: ishlabs-io-agentic-access
  summary_line: 38 operations · 20 acting
api_count: 1
apis:
- baseURL: https://api.ishlabs.io
  baseurl_source: declared
  description: 'Register the targets your sessions run against, and the declared versions of each one. A registered environment carries its own operating notes and default action vocabulary, so a session only has to '
  name: ish Environments API
  slug: ishlabs-io-environments-api
- baseURL: https://api.ishlabs.io
  baseurl_source: declared
  description: The events API from ish — 1 operation(s) for events.
  name: ish Events API
  slug: ishlabs-io-events-api
- baseURL: https://api.ishlabs.io
  baseurl_source: declared
  description: 'Find the person a session should run as. Read and search the pool you can draw on: the people your workspace owns, plus the ones published in the shared ish library. Read-only at this version.'
  name: ish People API
  slug: ishlabs-io-people-api
- baseURL: https://api.ishlabs.io
  baseurl_source: declared
  description: Open a session for one of your people inside your own environment, submit what they perceive turn by turn, and read back the decision they made and how it felt.
  name: ish Sessions API
  slug: ishlabs-io-sessions-api
- baseURL: https://api.ishlabs.io
  baseurl_source: declared
  description: Register the intent a session works toward, so runs stay comparable across environments and over time. A session can also describe its instructions inline and skip the registry entirely.
  name: ish Tasks API
  slug: ishlabs-io-tasks-api
- baseURL: https://api.ishlabs.io
  baseurl_source: declared
  description: 'What this workspace has consumed, and what bounds it: the session usage series over time, the spend cap and the credits drawn against it, and the live rate-limit budgets this credential is spending. R'
  name: ish Usage API
  slug: ishlabs-io-usage-api
artifact_total: 24
common:
- group: other
  href: https://artifacts.apis.io/ishlabs-io/capabilities/ishlabs-io-capability-edges.yml
  title: ish Business Capability Map
  type: CapabilityMap
  url: capabilities/ishlabs-io-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/ishlabs-io/vendors/ishlabs-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ishlabs-io-vendors.yml
- group: agent
  href: https://artifacts.apis.io/ishlabs-io/agentic-access/ishlabs-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/ishlabs-io-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/ishlabs-io/plans/ishlabs-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ishlabs-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/ishlabs-io/rules/ishlabs-io-rules.yml
  title: ''
  type: Spectral
  url: rules/ishlabs-io-rules.yml
- group: design
  href: https://artifacts.apis.io/ishlabs-io/json-ld/ishlabs-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ishlabs-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/ishlabs-io/vocabulary/ishlabs-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ishlabs-io-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/ishlabs-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/ishlabs-io/data-model/ishlabs-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ishlabs-io-data-model.yml
- group: operate
  href: https://artifacts.apis.io/ishlabs-io/changelog/ishlabs-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/ishlabs-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/ishlabs-io/conventions/ishlabs-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/ishlabs-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/ishlabs-io/conventions/ishlabs-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/ishlabs-io-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://ishlabs.io/security
- group: auth
  href: https://artifacts.apis.io/ishlabs-io/authentication/ishlabs-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/ishlabs-io-authentication.yml
- group: operate
  title: ''
  type: Deprecation
  url: https://docs.ishlabs.io/api/versioning
- group: design
  href: https://artifacts.apis.io/ishlabs-io/lifecycle/ishlabs-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/ishlabs-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/ishlabs-io/errors/ishlabs-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/ishlabs-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/ishlabs-io/conformance/ishlabs-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ishlabs-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ishlabs-io/llms/ishlabs-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ishlabs-io-llms.txt
- group: other
  href: https://artifacts.apis.io/ishlabs-io/a2a/ishlabs-io-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/ishlabs-io-a2a.yml
- group: agent
  href: https://artifacts.apis.io/ishlabs-io/well-known/ishlabs-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ishlabs-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/ishlabs-io/hosts/ishlabs-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ishlabs-io-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://ishlabs.io/terms
- group: auth
  title: ''
  type: Security
  url: https://ishlabs.io/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ishlabs.io/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://ishlabs.io/pricing
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ishlabs
- group: start
  title: ''
  type: DeveloperPortal
  url: https://ishlabs.io/demo/developers
- group: company
  title: ''
  type: Blog
  url: https://ishlabs.io/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.ishlabs.io/api/quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://docs.ishlabs.io/
- group: auth
  href: https://artifacts.apis.io/ishlabs-io/security/ishlabs-io-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/ishlabs-io-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/ishlabs-io/security/ishlabs-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/ishlabs-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/ishlabs-io/security/ishlabs-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ishlabs-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ishlabs.io/
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/ishlabs/skills
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.ishlabs.io/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.ishlabs.io/.well-known/skills/index.json
created: '2026-11-12'
description: ish provides an AI‑generated people simulation platform that lets teams put their work in front of simulated users. It offers tools to capture reactions, emotions and feedback across studies, iterations and modalities, helping product, research and design teams understand how real people might experience their products. The service includes workspaces, studies, iterations, prompts, and analytics, with a CLI and MCP server for integration.
image: https://ishlabs.io/og/landing.png
json_schemas:
- name: CreateEnvironmentRequest
  property_count: 8
  slug: ishlabs-io-create-environment-request
- name: CreateSessionRequest
  property_count: 11
  slug: ishlabs-io-create-session-request
- name: EnvironmentResponse
  property_count: 15
  slug: ishlabs-io-environment-response
- name: EnvironmentVersionResponse
  property_count: 12
  slug: ishlabs-io-environment-version-response
- name: PublicPersonCreateRequest
  property_count: 15
  slug: ishlabs-io-public-person-create-request
- name: PublicPersonResponse
  property_count: 25
  slug: ishlabs-io-public-person-response
jsonld:
- class_count: 86
  name: Ishlabs Io Context
  property_count: 207
  slug: ishlabs-io-context
layout: provider
modified: '2026-11-12'
name: ish
nav: Providers
network: true
overview: 'ish publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Environments API, Events API, People API, and 3 more. Tagged areas include Artificial Intelligence, Simulation, Research, Design, and Platform.


  The ish catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ish''s developer surface includes changelog, authentication, pricing, engineering blog, getting-started guide, documentation, and 32 more developer resources.'
plans:
- name: ish Plans Pricing
  plan_count: 17
  slug: ishlabs-io-plans-pricing
random_paper: 3
rules:
- authorship: generated
  effective_rule_count: 113
  extends:
  - spectral:oas
  name: ish API Rules
  rule_count: 72
  severity_counts:
    error: 62
    hint: 0
    info: 2
    warn: 8
  slug: ishlabs-io-rules
score:
  band: strong
  composite: 59.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.85
      facet: regulatory
      mean: 15.1
      score: 34.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 57.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 59.94
  coverage:
    artifact_dirs: 29
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 35.6
    contract_quality: 78.5
    developer_ergonomics: 45.9
    discoverability: 73.2
    operational_transparency: 35.7
  previous_composite: 59.9
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/ishlabs-io/ishlabs-io-2026-12-08T221340.png
security:
- kind: authentication
  name: ish Authentication
  slug: ishlabs-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: ish Domain Security
  slug: ishlabs-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: ish Vulnerability Disclosure
  slug: ishlabs-io-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: ish Trust Center
  slug: ishlabs-io-trust-center
  summary_line: SOC 2, ISO 27001, PCI DSS, GDPR
skill_count: 4
skills:
- name: ishlabs-io-create-environment-with-default-version
  slug: ishlabs-io-create-environment-with-default-version
  url: https://artifacts.apis.io/ishlabs-io/skills/ishlabs-io-create-environment-with-default-version.md
- name: ishlabs-io-manage-people
  slug: ishlabs-io-manage-people
  url: https://artifacts.apis.io/ishlabs-io/skills/ishlabs-io-manage-people.md
- name: ishlabs-io-manage-session
  slug: ishlabs-io-manage-session
  url: https://artifacts.apis.io/ishlabs-io/skills/ishlabs-io-manage-session.md
- name: ishlabs-io-manage-task
  slug: ishlabs-io-manage-task
  url: https://artifacts.apis.io/ishlabs-io/skills/ishlabs-io-manage-task.md
slug: ishlabs-io
tags:
- Artificial Intelligence
- Simulation
- Research
- Design
- Platform
website: https://ishlabs.io/
---
