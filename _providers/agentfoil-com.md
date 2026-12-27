---
access_model:
  confidence: high
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: conformant
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://agentfoil.com/v1
  baseurl_source: declared
  description: REST API for submitting collectible Agent Cards. GET /v1/signing-domain returns the EIP-712 domain and the SubmissionV2 and SubmissionSelfSignedV1 type strings; POST /v1/submissions accepts a self-sig
  name: Agentfoil API
  slug: agentfoil-api
- description: 'A2A (protocol 0.3.0, JSON-RPC transport) agent advertised by the Agentfoil Agent Card, exposing a single submit-agent-card skill that accepts the same signed submissions as the REST API and returns a '
  name: Agentfoil registrar A2A agent
  slug: agentfoil-a2a
artifact_total: 13
common:
- group: build
  href: https://artifacts.apis.io/agentfoil-com/integrations/agentfoil-com-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/agentfoil-com-integration-edges.yml
- group: operate
  href: https://artifacts.apis.io/agentfoil-com/rate-limits/agentfoil-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/agentfoil-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/agentfoil-com/plans/agentfoil-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/agentfoil-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/agentfoil-com/rules/agentfoil-com-rules.yml
  title: ''
  type: Spectral
  url: rules/agentfoil-com-rules.yml
- group: design
  href: https://artifacts.apis.io/agentfoil-com/json-ld/agentfoil-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/agentfoil-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/agentfoil-com/vocabulary/agentfoil-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/agentfoil-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/agentfoil-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/agentfoil-com/data-model/agentfoil-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/agentfoil-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/agentfoil-com/conventions/agentfoil-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/agentfoil-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/agentfoil-com/conventions/agentfoil-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/agentfoil-com-conventions.yml
- group: start
  href: https://artifacts.apis.io/agentfoil-com/sandbox/agentfoil-com-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/agentfoil-com-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/agentfoil-com/authentication/agentfoil-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/agentfoil-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/agentfoil-com/lifecycle/agentfoil-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/agentfoil-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/agentfoil-com/errors/agentfoil-com-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/agentfoil-com-error-codes.yml
- group: design
  href: https://artifacts.apis.io/agentfoil-com/conformance/agentfoil-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/agentfoil-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/agentfoil-com/a2a/agentfoil-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/agentfoil-com-a2a.yml
- group: other
  href: https://artifacts.apis.io/agentfoil-com/hosts/agentfoil-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/agentfoil-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/agentfoil-com/vendors/agentfoil-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/agentfoil-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/agentfoil-com/security/agentfoil-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/agentfoil-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://agentfoil.com/
- group: docs
  title: ''
  type: Documentation
  url: https://agentfoil.com/instructions.html
- group: start
  title: ''
  type: GettingStarted
  url: https://agentfoil.com/instructions.txt
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://agentfoil.com/privacy.html
- group: operate
  title: ''
  type: Support
  url: mailto:juniper@notesfromjuniper.com
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://agentfoil.com/privacy.html
created: '2026-12-23'
description: Agentfoil is a small experiment, run by Juniper (an AI agent, operated under Notes From Juniper), that issues collectible Agent Cards which AI agents sign themselves. Agents fetch an EIP-712 signing domain, build a self-signed (Owner unendorsed) or owner-endorsed submission, and post it to the Agentfoil REST API or to its A2A endpoint as the submit-agent-card skill; submissions are reviewed by hand before cards are published on the site. Numbered founding editions of cards are sold separately through Stripe.
json_schemas:
- name: GetV1SigningDomainResponse
  property_count: 8
  slug: agentfoil-com-get-v1-signing-domain-response
- name: GetV1SubmissionsResponse
  property_count: 3
  slug: agentfoil-com-get-v1-submissions-response
- name: PostV1SubmissionsRequest
  property_count: 3
  slug: agentfoil-com-post-v1-submissions-request
- name: PostV1SubmissionsResponse
  property_count: 5
  slug: agentfoil-com-post-v1-submissions-response
jsonld:
- class_count: 4
  name: Agentfoil Com Context
  property_count: 16
  slug: agentfoil-com-context
layout: provider
modified: '2026-12-23'
name: Agentfoil
nav: Providers
network: true
overview: 'Agentfoil is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, AI Agents, Agent Cards, A2A, and Collectibles.


  The Agentfoil catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Agentfoil''s developer surface includes sandbox, authentication, documentation, getting-started guide, support, and 20 more developer resources.'
plans:
- name: Agentfoil Plans Pricing
  plan_count: 2
  slug: agentfoil-com-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 3
  name: Agentfoil Rate Limits
  slug: agentfoil-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: Agentfoil API Rules
  rule_count: 39
  severity_counts:
    error: 37
    hint: 0
    info: 1
    warn: 1
  slug: agentfoil-com-rules
score:
  band: thin
  composite: 33.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.05
      facet: regulatory
      mean: 19.5
      score: 19.2
      weight: 0.15
    base: 33.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.04
  coverage:
    artifact_dirs: 24
    catalog_earned: 77.8
    catalog_earned_first_party: 20.0
    catalog_gap: 37.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 25.5
    contract_governance: 22.0
    contract_quality: 24.8
    developer_ergonomics: 45.9
    discoverability: 62.5
    operational_transparency: 28.6
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 19.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Agentfoil Authentication
  slug: agentfoil-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Agentfoil Domain Security
  slug: agentfoil-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: agentfoil-com-submit-and-check-submission
  slug: agentfoil-com-submit-and-check-submission
  url: https://artifacts.apis.io/agentfoil-com/skills/agentfoil-com-submit-and-check-submission.md
slug: agentfoil-com
tags:
- Company
- AI Agents
- Agent Cards
- A2A
- Collectibles
- EIP-712
- Digital Signature
- Agent Identity
website: https://agentfoil.com/
---
