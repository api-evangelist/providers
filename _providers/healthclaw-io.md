---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.7
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: 'FHIR REST facade at /r6/fhir that fronts a local store or any upstream FHIR server with the guardrail stack: redacted reads and searches, step-up-authorized creates and updates, $validate, SDC $popula'
  name: HealthClaw Guardrails FHIR API
  slug: fhir-api
- description: Streamable HTTP Model Context Protocol server (io.github.aks129/healthclaw-guardrails in the official MCP Registry) whose tools read, search, validate and propose FHIR writes through the guardrail pro
  name: HealthClaw Guardrails MCP Server
  slug: mcp-server
artifact_total: 24
common:
- group: operate
  href: https://artifacts.apis.io/healthclaw-io/rate-limits/healthclaw-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/healthclaw-io-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/healthclaw-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/healthclaw-io/changelog/healthclaw-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/healthclaw-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/healthclaw-io/conventions/healthclaw-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/healthclaw-io-conventions.yml
- group: start
  href: https://artifacts.apis.io/healthclaw-io/sandbox/healthclaw-io-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/healthclaw-io-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/healthclaw-io/authentication/healthclaw-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/healthclaw-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/healthclaw-io/scopes/healthclaw-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/healthclaw-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/healthclaw-io/lifecycle/healthclaw-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/healthclaw-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/healthclaw-io/conformance/healthclaw-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/healthclaw-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/healthclaw-io/well-known/healthclaw-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/healthclaw-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/healthclaw-io/hosts/healthclaw-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/healthclaw-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/healthclaw-io/integrations/healthclaw-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/healthclaw-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/healthclaw-io/vendors/healthclaw-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/healthclaw-io-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://healthclaw.io/security
- group: auth
  href: https://artifacts.apis.io/healthclaw-io/security/healthclaw-io-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/healthclaw-io-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/healthclaw-io/security/healthclaw-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/healthclaw-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/healthclaw-io/security/healthclaw-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/healthclaw-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://healthclaw.io/
- group: docs
  title: ''
  type: Documentation
  url: https://healthclaw.io/wiki
- group: start
  title: ''
  type: GettingStarted
  url: https://healthclaw.io/static/healthclaw-quickstart.pdf
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/aks129/HealthClawGuardrails
- group: operate
  title: ''
  type: Roadmap
  url: https://github.com/aks129/HealthClawGuardrails/blob/main/ROADMAP.md
- group: operate
  title: ''
  type: ChangeLog
  url: https://github.com/aks129/HealthClawGuardrails/blob/main/CHANGELOG.md
- group: commercial
  title: ''
  type: TermsOfService
  url: https://healthclaw.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://healthclaw.io/privacy
- group: operate
  title: ''
  type: Support
  url: https://healthclaw.io/faq
- group: company
  title: ''
  type: About
  url: https://healthclaw.io/about
- group: other
  href: https://artifacts.apis.io/healthclaw-io/fhir/healthclaw-io-fhir-capabilitystatement.json
  title: ''
  type: CapabilityStatement
  url: fhir/healthclaw-io-fhir-capabilitystatement.json
- group: other
  href: https://artifacts.apis.io/healthclaw-io/well-known/healthclaw-io-smart-configuration.json
  title: ''
  type: SMARTConfiguration
  url: well-known/healthclaw-io-smart-configuration.json
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://healthclaw.io/privacy
- group: other
  title: ''
  type: Subprocessors
  url: https://healthclaw.io/privacy
created: '2026-12-25'
description: HealthClaw (healthclaw.io) builds HealthClaw Guardrails, an MIT-licensed open reference implementation of the guardrail layer between AI agents and FHIR clinical data, built and maintained by Vestel AI LLC (Pennsylvania). Every agent request passes through PHI redaction, FHIR $validate, R6 Permission $evaluate, HMAC step-up tokens for writes, a human confirmation gate and an append-only AuditEvent trail. It exposes a FHIR REST facade (FHIR R4 US Core and R6 ballot resources) with SMART on FHIR OAuth discovery, and a Model Context Protocol server published in the official MCP Registry, with a keyless public demo endpoint pinned to a synthetic tenant and an authenticated production endpoint.
image: https://healthclaw.io/static/og.png
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.healthclaw.io over streamable HTTP requiring an API key; 26 tools listed.
  name: HealthClaw MCP Server
  slug: io-github-aks129-healthclaw-guardrails
modified: '2026-12-25'
name: HealthClaw
nav: Providers
network: true
overview: 'HealthClaw is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, FHIR, MCP, and AI Agents.


  HealthClaw''s developer surface includes changelog, sandbox, authentication, documentation, getting-started guide, support, and 25 more developer resources.'
plans:
- name: HealthClaw Plans Pricing
  plan_count: 0
  slug: healthclaw-io-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 2
  name: HealthClaw Rate Limits
  slug: healthclaw-io-rate-limits
scopes:
- name: HealthClaw Scopes
  scope_count: 7
  slug: healthclaw-io-scopes
  summary_line: 7 scopes
score:
  band: developing
  composite: 47.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 6.06
      facet: regulatory
      mean: 12.1
      score: 52.5
      weight: 0.15
    base: 41.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.91
  coverage:
    artifact_dirs: 18
    catalog_earned: 45.0
    catalog_earned_first_party: 8.0
    catalog_gap: 70.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 23.4
    contract_governance: 18.2
    contract_quality: 44.4
    developer_ergonomics: 51.2
    discoverability: 68.3
    operational_transparency: 52.4
  provenance:
    conformance: first-party
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 52.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: HealthClaw Authentication
  slug: healthclaw-io-authentication
  summary_line: 4 schemes
- kind: domain-security
  name: HealthClaw Domain Security
  slug: healthclaw-io-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: HealthClaw Vulnerability Disclosure
  slug: healthclaw-io-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: HealthClaw Trust Center
  slug: healthclaw-io-trust-center
  summary_line: trust center published
skill_count: 14
skills:
- name: check-sources
  slug: healthclaw-io-check-sources
  url: https://artifacts.apis.io/healthclaw-io/skills/healthclaw-io-check-sources.md
- name: curatr
  slug: healthclaw-io-curatr
  url: https://artifacts.apis.io/healthclaw-io/skills/healthclaw-io-curatr.md
- name: fasten-connect
  slug: healthclaw-io-fasten-connect
  url: https://artifacts.apis.io/healthclaw-io/skills/healthclaw-io-fasten-connect.md
- name: fhir-r6-guardrails
  slug: healthclaw-io-fhir-r6-guardrails
  url: https://artifacts.apis.io/healthclaw-io/skills/healthclaw-io-fhir-r6-guardrails.md
- name: fhir-upstream-proxy
  slug: healthclaw-io-fhir-upstream-proxy
  url: https://artifacts.apis.io/healthclaw-io/skills/healthclaw-io-fhir-upstream-proxy.md
- name: getting-started
  slug: healthclaw-io-getting-started
  url: https://artifacts.apis.io/healthclaw-io/skills/healthclaw-io-getting-started.md
- name: healthbankone
  slug: healthclaw-io-healthbankone
  url: https://artifacts.apis.io/healthclaw-io/skills/healthclaw-io-healthbankone.md
- name: healthex-export-redacted
  slug: healthclaw-io-healthex-export-redacted
  url: https://artifacts.apis.io/healthclaw-io/skills/healthclaw-io-healthex-export-redacted.md
- name: healthex-export
  slug: healthclaw-io-healthex-export
  url: https://artifacts.apis.io/healthclaw-io/skills/healthclaw-io-healthex-export.md
- name: hermes
  slug: healthclaw-io-hermes
  url: https://artifacts.apis.io/healthclaw-io/skills/healthclaw-io-hermes.md
- name: hypertension-coordinator
  slug: healthclaw-io-hypertension-coordinator
  url: https://artifacts.apis.io/healthclaw-io/skills/healthclaw-io-hypertension-coordinator.md
- name: personal-health-records
  slug: healthclaw-io-personal-health-records
  url: https://artifacts.apis.io/healthclaw-io/skills/healthclaw-io-personal-health-records.md
- name: phi-redaction
  slug: healthclaw-io-phi-redaction
  url: https://artifacts.apis.io/healthclaw-io/skills/healthclaw-io-phi-redaction.md
- name: share-health-qr
  slug: healthclaw-io-share-health-qr
  url: https://artifacts.apis.io/healthclaw-io/skills/healthclaw-io-share-health-qr.md
slug: healthclaw-io
tags:
- Company
- Healthcare
- FHIR
- MCP
- AI Agents
- Guardrails
- PHI Redaction
- SMART on FHIR
- Open Source
- Audit
website: https://healthclaw.io/
---
