---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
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
    agent_card: conformant
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: true
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: documented
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: true
  schema_version: '0.2'
  score: 75.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: Email-Validation.org Agentic Access
  operation_count: 18
  slug: email-validation-org-agentic-access
  summary_line: 18 operations · 5 acting
api_count: 1
apis:
- baseURL: https://api.email-validation.org
  baseurl_source: declared
  description: Agent2Agent (A2A) protocol endpoint and agent card for AI agents.
  name: Email-Validation.org A2A API
  slug: email-validation-org-a2a-api
- baseURL: https://api.email-validation.org
  baseurl_source: declared
  description: Credits and usage.
  name: Email-Validation.org Account API
  slug: email-validation-org-account-api
- baseURL: https://api.email-validation.org
  baseurl_source: declared
  description: Check lists of up to 1,000,000 rows.
  name: Email-Validation.org Bulk jobs API
  slug: email-validation-org-bulk-jobs-api
- baseURL: https://api.email-validation.org
  baseurl_source: declared
  description: 'Hosted remote Model Context Protocol server for AI agents at https://api.email-validation.org/mcp (EU data residency: https://api-eu.email-validation.org/mcp), served over Streamable HTTP and stateles'
  name: Email-Validation.org MCP API
  slug: email-validation-org-mcp-api
- baseURL: https://api.email-validation.org
  baseurl_source: declared
  description: Service status, the latency test and this document.
  name: Email-Validation.org Service API
  slug: email-validation-org-service-api
- baseURL: https://api.email-validation.org
  baseurl_source: declared
  description: Check single addresses.
  name: Email-Validation.org Validation API
  slug: email-validation-org-validation-api
artifact_total: 25
asyncapis:
- description: ''
  name: Email Validation Org Webhooks
  slug: email-validation-org-webhooks
common:
- group: other
  href: https://artifacts.apis.io/email-validation-org/capabilities/email-validation-org-capability-edges.yml
  title: Email-Validation.org Business Capability Map
  type: CapabilityMap
  url: capabilities/email-validation-org-capability-edges.yml
- group: build
  href: https://artifacts.apis.io/email-validation-org/mcp/email-validation-org-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/email-validation-org-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/email-validation-org/mcp/email-validation-org-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/email-validation-org-mcp.yml
- group: build
  href: https://artifacts.apis.io/email-validation-org/integrations/email-validation-org-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/email-validation-org-integration-edges.yml
- group: agent
  href: https://artifacts.apis.io/email-validation-org/agentic-access/email-validation-org-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/email-validation-org-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/email-validation-org/rate-limits/email-validation-org-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/email-validation-org-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/email-validation-org/plans/email-validation-org-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/email-validation-org-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/email-validation-org/rules/email-validation-org-rules.yml
  title: ''
  type: Spectral
  url: rules/email-validation-org-rules.yml
- group: design
  href: https://artifacts.apis.io/email-validation-org/json-ld/email-validation-org-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/email-validation-org-context.jsonld
- group: design
  href: https://artifacts.apis.io/email-validation-org/vocabulary/email-validation-org-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/email-validation-org-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/email-validation-org/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/email-validation-org/asyncapi/email-validation-org-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/email-validation-org-webhooks.yml
- group: design
  href: https://artifacts.apis.io/email-validation-org/data-model/email-validation-org-data-model.yml
  title: ''
  type: DataModel
  url: data-model/email-validation-org-data-model.yml
- group: design
  href: https://artifacts.apis.io/email-validation-org/conventions/email-validation-org-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/email-validation-org-conventions.yml
- group: design
  href: https://artifacts.apis.io/email-validation-org/conventions/email-validation-org-conventions.yml
  title: ''
  type: Conventions
  url: conventions/email-validation-org-conventions.yml
- group: auth
  href: https://artifacts.apis.io/email-validation-org/authentication/email-validation-org-authentication.yml
  title: ''
  type: Authentication
  url: authentication/email-validation-org-authentication.yml
- group: design
  href: https://artifacts.apis.io/email-validation-org/errors/email-validation-org-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/email-validation-org-problem-types.yml
- group: design
  href: https://artifacts.apis.io/email-validation-org/conformance/email-validation-org-conformance.yml
  title: ''
  type: Conformance
  url: conformance/email-validation-org-conformance.yml
- group: agent
  href: https://artifacts.apis.io/email-validation-org/llms/email-validation-org-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/email-validation-org-llms.txt
- group: other
  href: https://artifacts.apis.io/email-validation-org/a2a/email-validation-org-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/email-validation-org-a2a.yml
- group: auth
  href: https://artifacts.apis.io/email-validation-org/well-known/email-validation-org-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/email-validation-org-security.txt
- group: agent
  href: https://artifacts.apis.io/email-validation-org/well-known/email-validation-org-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/email-validation-org-well-known.yml
- group: other
  href: https://artifacts.apis.io/email-validation-org/hosts/email-validation-org-hosts.yml
  title: ''
  type: Hosts
  url: hosts/email-validation-org-hosts.yml
- group: other
  href: https://artifacts.apis.io/email-validation-org/vendors/email-validation-org-vendors.yml
  title: ''
  type: Vendors
  url: vendors/email-validation-org-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://email-validation.org/status/
- group: auth
  title: ''
  type: Security
  url: https://email-validation.org/security/
- group: start
  title: ''
  type: Login
  url: https://email-validation.org/signin/
- group: operate
  title: ''
  type: ChangeLog
  url: https://email-validation.org/changelog/
- group: start
  title: ''
  type: GettingStarted
  url: https://email-validation.org/docs/quickstart/
- group: auth
  href: https://artifacts.apis.io/email-validation-org/security/email-validation-org-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/email-validation-org-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/email-validation-org/security/email-validation-org-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/email-validation-org-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://email-validation.org
- group: docs
  title: ''
  type: Documentation
  url: https://email-validation.org/docs/api-reference/
- group: commercial
  title: ''
  type: Pricing
  url: https://email-validation.org/pricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://email-validation.org/legal/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://email-validation.org/legal/privacy/
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://email-validation.org/.well-known/agent-skills/index.json
created: '2026-11-24'
description: Email-Validation.org provides a fast, accurate email validation and verification API. It allows developers to check whether an email address can receive mail before sending, offering up to 500 free credits on sign‑up and 5 free checks per day without an account, shared per network. Single checks wait up to a configurable timeout (10 seconds by default, 5 to 15); a check that times out returns unknown and is free, and unknown results do not consume credits. Pricing is one-time, pay-as-you-go credit packs from 10,000 credits for $22 up to 50,000,000 credits, with no subscription and no per-seat charge; credits last 24 months, and a single bulk upload holds up to 1,000,000 rows. A hosted MCP server (Streamable HTTP, stateless) accepts an API key as a Bearer token or an OAuth browser sign-in. It supports bulk verification, integrates with platforms like Zapier and HubSpot, and offers detailed status codes and documentation for developers.
image: https://email-validation.org/og-image.jpg
json_schemas:
- name: BulkJob
  property_count: 18
  slug: email-validation-org-bulk-job
- name: LatencyTest
  property_count: 4
  slug: email-validation-org-latency-test
- name: ServiceStatus
  property_count: 3
  slug: email-validation-org-service-status
- name: UsageResponse
  property_count: 5
  slug: email-validation-org-usage-response
- name: ValidateRequest
  property_count: 4
  slug: email-validation-org-validate-request
- name: ValidationResult
  property_count: 18
  slug: email-validation-org-validation-result
jsonld:
- class_count: 25
  name: Email Validation Org Context
  property_count: 66
  slug: email-validation-org-context
layout: provider
mcp_servers:
- description: Remote MCP server at api.email-validation.org requiring an API key; 6 tools listed.
  name: Email-Validation.org MCP server
  slug: email-validation-org-mcp-server
modified: '2026-12-05'
name: Email-Validation.org
nav: Providers
network: true
overview: 'Email-Validation.org publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including A2A API, Account API, Bulk jobs API, and 3 more. Tagged areas include Company, Email, Validation, and Verification.


  The Email-Validation.org catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Email-Validation.org''s developer surface includes authentication, changelog, getting-started guide, documentation, pricing, and 32 more developer resources.'
plans:
- name: Email-Validation.org Plans Pricing
  plan_count: 12
  slug: email-validation-org-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 5
  name: Email-Validation.org Rate Limits
  slug: email-validation-org-rate-limits
rules:
- authorship: generated
  effective_rule_count: 108
  extends:
  - spectral:oas
  name: Email-Validation.org API Rules
  rule_count: 67
  severity_counts:
    error: 60
    hint: 0
    info: 5
    warn: 2
  slug: email-validation-org-rules
score:
  band: strong
  composite: 61.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.88
      facet: regulatory
      mean: 15.1
      score: 34.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 59.73
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.9
  coverage:
    artifact_dirs: 28
    catalog_earned: 81.8
    catalog_earned_first_party: 24.0
    catalog_gap: 33.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 82.5
    developer_ergonomics: 34.3
    discoverability: 76.7
    operational_transparency: 73.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 61.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 6
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 34.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Email-Validation.org Authentication
  slug: email-validation-org-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Email-Validation.org Domain Security
  slug: email-validation-org-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Email-Validation.org Vulnerability Disclosure
  slug: email-validation-org-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: email-validation-org-a2a-request-flow
  slug: email-validation-org-a2a-request-flow
  url: https://artifacts.apis.io/email-validation-org/skills/email-validation-org-a2a-request-flow.md
- name: email-validation-org-bulk-job-workflow
  slug: email-validation-org-bulk-job-workflow
  url: https://artifacts.apis.io/email-validation-org/skills/email-validation-org-bulk-job-workflow.md
- name: email-validation-org-validate-email
  slug: email-validation-org-validate-email
  url: https://artifacts.apis.io/email-validation-org/skills/email-validation-org-validate-email.md
slug: email-validation-org
tags:
- Company
- Email
- Validation
- Verification
website: https://email-validation.org
---
