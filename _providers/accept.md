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
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: documented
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
    pagination_ratio: false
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
  score: 33.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 19
  human_in_the_loop: 17
  name: Accept Agentic Access
  operation_count: 83
  slug: accept-agentic-access
  summary_line: 83 operations · 19 acting · 17 human-in-the-loop
api_count: 1
apis:
- baseURL: https://midas.accept.io
  baseurl_source: declared
  description: The Agents API from Accept — 1 operation(s) for agents.
  name: Accept Agents API
  slug: accept-agents-api
- baseURL: https://midas.accept.io
  baseurl_source: declared
  description: The Aisystems API from Accept — 5 operation(s) for aisystems.
  name: Accept Aisystems API
  slug: accept-aisystems-api
- baseURL: https://midas.accept.io
  baseurl_source: declared
  description: The Capabilities API from Accept — 5 operation(s) for capabilities.
  name: Accept Capabilities API
  slug: accept-capabilities-api
- baseURL: https://midas.accept.io
  baseurl_source: declared
  description: The Coverage API from Accept — 1 operation(s) for coverage.
  name: Accept Coverage API
  slug: accept-coverage-api
- baseURL: https://midas.accept.io
  baseurl_source: declared
  description: The Decisions API from Accept — 1 operation(s) for decisions.
  name: Accept Decisions API
  slug: accept-decisions-api
- baseURL: https://midas.accept.io
  baseurl_source: declared
  description: The Drift API from Accept — 15 operation(s) for drift.
  name: Accept Drift API
  slug: accept-drift-api
- baseURL: https://midas.accept.io
  baseurl_source: declared
  description: The Envelopes API from Accept — 2 operation(s) for envelopes.
  name: Accept Envelopes API
  slug: accept-envelopes-api
- baseURL: https://midas.accept.io
  baseurl_source: declared
  description: The Escalation Targets API from Accept — 4 operation(s) for escalation targets.
  name: Accept Escalation Targets API
  slug: accept-escalation-targets-api
- baseURL: https://midas.accept.io
  baseurl_source: declared
  description: The Escalations API from Accept — 1 operation(s) for escalations.
  name: Accept Escalations API
  slug: accept-escalations-api
- baseURL: https://midas.accept.io
  baseurl_source: declared
  description: The Evaluate API from Accept — 1 operation(s) for evaluate.
  name: Accept Evaluate API
  slug: accept-evaluate-api
- baseURL: https://midas.accept.io
  baseurl_source: declared
  description: The Evidence API from Accept — 4 operation(s) for evidence.
  name: Accept Evidence API
  slug: accept-evidence-api
- baseURL: https://midas.accept.io
  baseurl_source: declared
  description: The Fail Mode Policies API from Accept — 3 operation(s) for fail mode policies.
  name: Accept Fail Mode Policies API
  slug: accept-fail-mode-policies-api
- baseURL: https://midas.accept.io
  baseurl_source: declared
  description: The Grants API from Accept — 2 operation(s) for grants.
  name: Accept Grants API
  slug: accept-grants-api
- baseURL: https://midas.accept.io
  baseurl_source: declared
  description: The Graphs API from Accept — 2 operation(s) for graphs.
  name: Accept Graphs API
  slug: accept-graphs-api
- baseURL: https://midas.accept.io
  baseurl_source: declared
  description: The Healthz API from Accept — 1 operation(s) for healthz.
  name: Accept Healthz API
  slug: accept-healthz-api
- baseURL: https://midas.accept.io
  baseurl_source: declared
  description: The Platform API from Accept — 1 operation(s) for platform.
  name: Accept Platform API
  slug: accept-platform-api
- baseURL: https://midas.accept.io
  baseurl_source: declared
  description: The Processes API from Accept — 3 operation(s) for processes.
  name: Accept Processes API
  slug: accept-processes-api
- baseURL: https://midas.accept.io
  baseurl_source: declared
  description: The Profiles API from Accept — 4 operation(s) for profiles.
  name: Accept Profiles API
  slug: accept-profiles-api
- baseURL: https://midas.accept.io
  baseurl_source: declared
  description: The Readyz API from Accept — 1 operation(s) for readyz.
  name: Accept Readyz API
  slug: accept-readyz-api
- baseURL: https://midas.accept.io
  baseurl_source: declared
  description: The Reviews API from Accept — 1 operation(s) for reviews.
  name: Accept Reviews API
  slug: accept-reviews-api
- baseURL: https://midas.accept.io
  baseurl_source: declared
  description: The Surfaces API from Accept — 4 operation(s) for surfaces.
  name: Accept Surfaces API
  slug: accept-surfaces-api
- baseURL: https://midas.accept.io
  baseurl_source: declared
  description: The Business Services API from Accept — 3 operation(s) for business services.
  name: Accept Business Services API
  slug: accept-business-services-api
- baseURL: https://midas.accept.io
  baseurl_source: declared
  description: The Control Plane API from Accept — 18 operation(s) for control plane.
  name: Accept Control Plane API
  slug: accept-control-plane-api
artifact_total: 54
asyncapis:
- description: External event contract for MIDAS decision governance. Events are written to a transactional outbox in the same Postgres transaction as domain state changes, then dispatched to Kafka by a background d
  name: MIDAS External Event Contract
  slug: accept-midas-asyncapi
collections:
- collection_type: open
  name: MIDAS Agents API
  slug: open-accept-agents-api
- collection_type: open
  name: MIDAS Agents Aisystems API
  slug: open-accept-aisystems-api
- collection_type: open
  name: MIDAS Agents Businessservices API
  slug: open-accept-businessservices-api
- collection_type: open
  name: MIDAS Agents Capabilities API
  slug: open-accept-capabilities-api
- collection_type: open
  name: MIDAS Agents Controlplane API
  slug: open-accept-controlplane-api
- collection_type: open
  name: MIDAS Agents Coverage API
  slug: open-accept-coverage-api
- collection_type: open
  name: MIDAS Agents Decisions API
  slug: open-accept-decisions-api
- collection_type: open
  name: MIDAS Agents Drift API
  slug: open-accept-drift-api
- collection_type: open
  name: MIDAS Agents Envelopes API
  slug: open-accept-envelopes-api
- collection_type: open
  name: MIDAS Agents Escalation Targets API
  slug: open-accept-escalation-targets-api
- collection_type: open
  name: MIDAS Agents Escalations API
  slug: open-accept-escalations-api
- collection_type: open
  name: MIDAS Agents Evaluate API
  slug: open-accept-evaluate-api
- collection_type: open
  name: MIDAS Agents Evidence API
  slug: open-accept-evidence-api
- collection_type: open
  name: MIDAS Agents Fail Mode Policies API
  slug: open-accept-fail-mode-policies-api
- collection_type: open
  name: MIDAS Agents Grants API
  slug: open-accept-grants-api
- collection_type: open
  name: MIDAS Agents Graphs API
  slug: open-accept-graphs-api
- collection_type: open
  name: MIDAS Agents Healthz API
  slug: open-accept-healthz-api
- collection_type: open
  name: MIDAS Agents Platform API
  slug: open-accept-platform-api
- collection_type: open
  name: MIDAS Agents Processes API
  slug: open-accept-processes-api
- collection_type: open
  name: MIDAS Agents Profiles API
  slug: open-accept-profiles-api
- collection_type: open
  name: MIDAS Agents Readyz API
  slug: open-accept-readyz-api
- collection_type: open
  name: MIDAS Agents Surfaces API
  slug: open-accept-surfaces-api
common:
- group: other
  href: https://artifacts.apis.io/accept/capabilities/accept-capability-edges.yml
  title: Accept Business Capability Map
  type: CapabilityMap
  url: capabilities/accept-capability-edges.yml
- group: company
  title: ''
  type: Website
  url: https://www.accept.io/
- group: other
  href: https://artifacts.apis.io/accept/overlays/accept-midas-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/accept-midas-overlay.yaml
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/accept-io/midas/issues
- group: operate
  title: ''
  type: Releases
  url: https://github.com/accept-io/midas/releases
- group: build
  title: ''
  type: CodeOfConduct
  url: https://github.com/accept-io/midas/blob/main/CODE_OF_CONDUCT.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/accept-io/midas/blob/main/CONTRIBUTING.md
- group: auth
  href: https://artifacts.apis.io/accept/security/accept-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/accept-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/accept/agentic-access/accept-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/accept-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/accept/authentication/accept-authentication.yml
  title: ''
  type: Authentication
  url: authentication/accept-authentication.yml
- group: design
  href: https://artifacts.apis.io/accept/asyncapi/accept-midas-asyncapi.yml
  title: ''
  type: Webhooks
  url: asyncapi/accept-midas-asyncapi.yml
- group: design
  href: https://artifacts.apis.io/accept/conventions/accept-conventions.yml
  title: ''
  type: Conventions
  url: conventions/accept-conventions.yml
- group: design
  href: https://artifacts.apis.io/accept/conventions/accept-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/accept-conventions.yml
- group: design
  href: https://artifacts.apis.io/accept/errors/accept-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/accept-problem-types.yml
- group: design
  href: https://artifacts.apis.io/accept/conformance/accept-conformance.yml
  title: ''
  type: Conformance
  url: conformance/accept-conformance.yml
- group: design
  href: https://artifacts.apis.io/accept/lifecycle/accept-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/accept-lifecycle.yml
- group: build
  href: https://artifacts.apis.io/accept/packages/accept-packages.yml
  title: ''
  type: Packages
  url: packages/accept-packages.yml
- group: agent
  href: https://artifacts.apis.io/accept/well-known/accept-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/accept-well-known.yml
- group: agent
  href: https://artifacts.apis.io/accept/mcp/accept-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/accept-mcp.yml
- group: agent
  href: https://artifacts.apis.io/accept/llms/accept-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/accept-llms.txt
- group: build
  href: https://artifacts.apis.io/accept/cli/accept-cli.yml
  title: ''
  type: CLI
  url: cli/accept-cli.yml
- group: operate
  href: https://artifacts.apis.io/accept/changelog/accept-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/accept-changelog.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/accept-io/midas/blob/main/CHANGELOG.md
- group: auth
  href: https://artifacts.apis.io/accept/security/accept-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/accept-vulnerability-disclosure.yml
- group: auth
  title: ''
  type: Security
  url: https://github.com/accept-io/midas/blob/main/SECURITY.md
- group: agent
  href: https://artifacts.apis.io/accept/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.accept.io
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/accept-io/midas/tree/main/docs
- group: docs
  title: ''
  type: APIReference
  url: https://github.com/accept-io/midas/blob/main/docs/api/http-api.md
- group: start
  title: ''
  type: GettingStarted
  url: https://github.com/accept-io/midas/blob/main/docs/getting-started.md
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/accept-io
- group: build
  title: ''
  type: SourceCode
  url: https://github.com/accept-io/midas
- group: operate
  title: ''
  type: Support
  url: https://github.com/accept-io/community
- group: company
  title: ''
  type: Blog
  url: https://www.accept.io/learn/learn-midas
- group: operate
  title: ''
  type: Roadmap
  url: https://github.com/accept-io/midas/blob/main/ROADMAP.md
- group: commercial
  title: ''
  type: License
  url: https://github.com/accept-io/midas/blob/main/LICENSE
- group: start
  href: https://artifacts.apis.io/accept/sandbox/accept-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/accept-sandbox.yml
- group: start
  title: ''
  type: Console
  url: https://midas.accept.io/explorer
created: '2026-07-17'
description: Accept Labs is the company behind MIDAS, an open-source authority-governance engine for autonomous decisions. MIDAS evaluates every agent or AI-system action against explicit authority, operational boundaries, and execution context before the action occurs, then produces exactly one outcome (accept, escalate, reject, or request_clarification) and one tamper-evident audit envelope. The platform is Apache-2.0 Go software with a runtime evaluation API (POST /v1/evaluate), a YAML control-plane for surfaces/profiles/grants, an evidence and integrity API, drift detection, an Explorer UI, and OIDC/local IAM. It is positioned for enterprise teams governing what automated actors are authorised to decide.
image: https://github.com/accept-io.png
layout: provider
modified: '2026-07-18'
name: Accept
nav: Providers
network: true
overview: 'Accept publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 23 APIs, including Agents API, Aisystems API, Capabilities API, and 20 more. Tagged areas include Company, Enterprise, Governance, AI Agents, and Authority.


  The Accept catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Accept''s developer surface includes authentication, CLI, changelog, documentation, API reference, getting-started guide, support, and 31 more developer resources.'
random_paper: 24
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: Accept API Rules
  rule_count: 55
  severity_counts:
    error: 42
    hint: 0
    info: 2
    warn: 11
  slug: accept-rules
score:
  band: developing
  composite: 42.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.09
      facet: regulatory
      mean: 15.1
      score: 22.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 42.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.73
  coverage:
    artifact_dirs: 32
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 54.1
    developer_ergonomics: 73.8
    discoverability: 66.1
    operational_transparency: 40.5
  previous_composite: 42.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 23
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/accept/accept-2026-07-25T181433.png
security:
- kind: authentication
  name: Accept Authentication
  slug: accept-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Accept Domain Security
  slug: accept-domain-security
  summary_line: TLSv1.3
- kind: vulnerability-disclosure
  name: Accept Vulnerability Disclosure
  slug: accept-vulnerability-disclosure
  summary_line: contact published
skill_count: 3
skills:
- name: Apply a MIDAS control-plane bundle
  slug: accept-apply-control-plane
  url: https://artifacts.apis.io/accept/skills/accept-apply-control-plane.md
- name: Evaluate an agent decision with MIDAS
  slug: accept-evaluate-decision
  url: https://artifacts.apis.io/accept/skills/accept-evaluate-decision.md
- name: Verify MIDAS decision evidence
  slug: accept-verify-evidence
  url: https://artifacts.apis.io/accept/skills/accept-verify-evidence.md
slug: accept
tags:
- Company
- Enterprise
- Governance
- AI Agents
- Authority
- Decision Governance
- Audit
- Open Source
- Real-Time
website: https://www.accept.io/
---
