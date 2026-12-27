---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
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
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 42.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Shasta Health Agentic Access
  operation_count: 3
  slug: shasta-health-agentic-access
  summary_line: 3 operations · 2 acting
api_count: 1
apis:
- baseURL: https://app.shasta.health
  baseurl_source: declared
  description: Submit insurance eligibility check requests and retrieve their status.
  name: Shasta Health Eligibility API
  slug: shasta-health-eligibility-api
- baseURL: https://app.shasta.health
  baseurl_source: declared
  description: Submit new leads to a configured task template.
  name: Shasta Health Leads API
  slug: shasta-health-leads-api
- baseURL: https://app.shasta.health
  baseurl_source: declared
  description: Webhook events fired by Shasta when async operations complete.
  name: Shasta Health Webhooks API
  slug: shasta-health-webhooks-api
artifact_total: 21
asyncapis:
- description: ''
  name: Shasta Health Webhooks
  slug: shasta-health-webhooks
common:
- group: agent
  href: https://artifacts.apis.io/shasta-health/agentic-access/shasta-health-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/shasta-health-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/shasta-health/rate-limits/shasta-health-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/shasta-health-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/shasta-health/plans/shasta-health-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/shasta-health-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/shasta-health/rules/shasta-health-rules.yml
  title: ''
  type: Spectral
  url: rules/shasta-health-rules.yml
- group: design
  href: https://artifacts.apis.io/shasta-health/json-ld/shasta-health-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/shasta-health-context.jsonld
- group: design
  href: https://artifacts.apis.io/shasta-health/vocabulary/shasta-health-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/shasta-health-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/shasta-health/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/shasta-health/asyncapi/shasta-health-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/shasta-health-webhooks.yml
- group: design
  href: https://artifacts.apis.io/shasta-health/data-model/shasta-health-data-model.yml
  title: ''
  type: DataModel
  url: data-model/shasta-health-data-model.yml
- group: design
  href: https://artifacts.apis.io/shasta-health/components/shasta-health-components.yml
  title: ''
  type: Components
  url: components/shasta-health-components.yml
- group: design
  href: https://artifacts.apis.io/shasta-health/conventions/shasta-health-conventions.yml
  title: ''
  type: Conventions
  url: conventions/shasta-health-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.shasta.health/trust
- group: design
  href: https://artifacts.apis.io/shasta-health/lifecycle/shasta-health-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/shasta-health-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/shasta-health/errors/shasta-health-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/shasta-health-problem-types.yml
- group: design
  href: https://artifacts.apis.io/shasta-health/conformance/shasta-health-conformance.yml
  title: ''
  type: Conformance
  url: conformance/shasta-health-conformance.yml
- group: other
  href: https://artifacts.apis.io/shasta-health/overlays/shasta-health-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/shasta-health-openapi-overlay.yaml
- group: build
  href: https://artifacts.apis.io/shasta-health/mcp/shasta-health-tool-crosswalk.yml
  title: ''
  type: X-ToolCrosswalk
  url: mcp/shasta-health-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/shasta-health/mcp/shasta-health-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/shasta-health-mcp.yml
- group: agent
  href: https://artifacts.apis.io/shasta-health/well-known/shasta-health-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/shasta-health-well-known.yml
- group: other
  href: https://artifacts.apis.io/shasta-health/hosts/shasta-health-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/shasta-health-hosts.yml
- group: build
  href: https://artifacts.apis.io/shasta-health/integrations/shasta-health-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/shasta-health-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/shasta-health/vendors/shasta-health-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/shasta-health-vendors.yml
- group: auth
  href: https://artifacts.apis.io/shasta-health/authentication/shasta-health-authentication.yml
  title: ''
  type: Authentication
  url: authentication/shasta-health-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://www.shasta.health
- group: docs
  title: ''
  type: Documentation
  url: https://docs.shasta.health/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.shasta.health/api-reference/eligibility/submit-an-eligibility-check
- group: auth
  title: ''
  type: Authentication
  url: https://docs.shasta.health/guides/api/authentication
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.shasta.health/guides/api/eligibility-check
- group: start
  title: ''
  type: Login
  url: https://app.shasta.health
- group: operate
  title: ''
  type: StatusPage
  url: https://shastahealth.statuspage.io/
- group: auth
  title: ''
  type: Security
  url: https://www.shasta.health/security
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.shasta.health/trust
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.shasta.health/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.shasta.health/privacy-policy
- group: auth
  href: https://artifacts.apis.io/shasta-health/security/shasta-health-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/shasta-health-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/shasta-health/security/shasta-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/shasta-health-domain-security.yml
created: '2026-12-23'
description: Shasta Health is a Y Combinator-backed company building AI agents for patient access in outpatient healthcare, notably physical therapy and rehab practices. Its agents answer patients by phone, text and web chat, handle fax intake, insurance verification, prior authorization and referrals, and then follow through on scheduling and record updates in the clinic's EMR, CRM and payer portals. Integration partners can use the documented HTTP API to submit insurance eligibility checks and new patient leads and to receive eligibility results by webhook. The company advertises HIPAA compliance and publishes a trust center and status page.
image: https://www.shasta.health/favicon/open-graph.png?v=20260724
json_schemas:
- name: EligibilityCheckRequest
  property_count: 14
  slug: shasta-health-eligibility-check-request
- name: EligibilityCheckResponse
  property_count: 21
  slug: shasta-health-eligibility-check-response
- name: EligibilityStatusResponse
  property_count: 2
  slug: shasta-health-eligibility-status-response
- name: NewLeadRequest
  property_count: 0
  slug: shasta-health-new-lead-request
- name: NewLeadResponse
  property_count: 2
  slug: shasta-health-new-lead-response
jsonld:
- class_count: 25
  name: Shasta Health Context
  property_count: 129
  slug: shasta-health-context
layout: provider
mcp_servers:
- description: Shasta Health advertises a public remote MCP server for its documentation site at https://docs.shasta.health/mcp, listed in https://docs.shasta.health/.well-known/mcp.json (authentication none). The s
  name: Shasta Health Docs MCP Server
  slug: shasta-health-docs-mcp-server
modified: '2026-12-23'
name: Shasta Health
nav: Providers
network: true
overview: 'Shasta Health publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Eligibility API, Leads API, and Webhooks API. Tagged areas include Company, Healthcare, AI Agents, Patient Access, and Insurance Eligibility.


  The Shasta Health catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Shasta Health''s developer surface includes authentication, documentation, API reference, getting-started guide, and 32 more developer resources.'
plans:
- name: Shasta Health Plans Pricing
  plan_count: 1
  slug: shasta-health-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 1
  name: Shasta Health Rate Limits
  slug: shasta-health-rate-limits
rules:
- authorship: generated
  effective_rule_count: 93
  extends:
  - spectral:oas
  name: Shasta Health API Rules
  rule_count: 52
  severity_counts:
    error: 49
    hint: 0
    info: 1
    warn: 2
  slug: shasta-health-rules
score:
  band: strong
  composite: 58.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.95
      facet: regulatory
      mean: 12.1
      score: 25.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 57.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 58.29
  coverage:
    artifact_dirs: 27
    catalog_earned: 78.8
    catalog_earned_first_party: 16.0
    catalog_gap: 36.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 57.4
    contract_governance: 35.6
    contract_quality: 78.8
    developer_ergonomics: 41.3
    discoverability: 68.3
    operational_transparency: 50.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 66.7
      total: 3
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 25.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Shasta Health Authentication
  slug: shasta-health-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Shasta Health Domain Security
  slug: shasta-health-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Shasta Health Trust Center
  slug: shasta-health-trust-center
  summary_line: HIPAA
skill_count: 3
skills:
- name: shasta-health-check-insurance-eligibility
  slug: shasta-health-check-insurance-eligibility
  url: https://artifacts.apis.io/shasta-health/skills/shasta-health-check-insurance-eligibility.md
- name: shasta
  slug: shasta-health-shasta
  url: https://artifacts.apis.io/shasta-health/skills/shasta-health-shasta.md
- name: shasta-health-submit-lead
  slug: shasta-health-submit-lead
  url: https://artifacts.apis.io/shasta-health/skills/shasta-health-submit-lead.md
slug: shasta-health
tags:
- Company
- Healthcare
- AI Agents
- Patient Access
- Insurance Eligibility
- Prior Authorization
- Physical Therapy
- Y Combinator
website: https://www.shasta.health
---
