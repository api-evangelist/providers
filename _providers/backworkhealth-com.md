---
access_model:
  confidence: high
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
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: true
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: false
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 54.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 14
  human_in_the_loop: 0
  name: Backwork Agentic Access
  operation_count: 31
  slug: backworkhealth-com-agentic-access
  summary_line: 31 operations · 14 acting
api_count: 1
apis:
- baseURL: https://backworkhealth.com/api/v1
  baseurl_source: declared
  description: Machine-readable tool manifest and controlled agent invocation
  name: Backwork Agent Tools API
  slug: backworkhealth-com-agent-tools-api
- baseURL: https://backworkhealth.com/api/v1
  baseurl_source: declared
  description: Entitlement-gated, immutable commercial release snapshots with evidence-bound metadata
  name: Backwork Certified Releases API
  slug: backworkhealth-com-certified-releases-api
- baseURL: https://backworkhealth.com/api/v1
  baseurl_source: declared
  description: Claim validation and denial-risk scoring
  name: Backwork Claims API
  slug: backworkhealth-com-claims-api
- baseURL: https://backworkhealth.com/api/v1
  baseurl_source: declared
  description: Medical code lookup (CPT, HCPCS, ICD-10)
  name: Backwork Codes API
  slug: backworkhealth-com-codes-api
- baseURL: https://backworkhealth.com/api/v1
  baseurl_source: declared
  description: Policy change review and acknowledgment workflow
  name: Backwork Compliance API
  slug: backworkhealth-com-compliance-api
- baseURL: https://backworkhealth.com/api/v1
  baseurl_source: declared
  description: Coverage criteria search and evaluation
  name: Backwork Coverage API
  slug: backworkhealth-com-coverage-api
- baseURL: https://backworkhealth.com/api/v1
  baseurl_source: declared
  description: Drug formulary and pharmacy benefit evidence
  name: Backwork Drugs API
  slug: backworkhealth-com-drugs-api
- baseURL: https://backworkhealth.com/api/v1
  baseurl_source: declared
  conformant_ops: 1
  description: API health and status endpoints
  name: Backwork Health API
  slug: backworkhealth-com-health-api
- baseURL: https://backworkhealth.com/api/v1
  baseurl_source: declared
  description: Coverage policy search, retrieval, and comparison
  name: Backwork Policies API
  slug: backworkhealth-com-policies-api
- baseURL: https://backworkhealth.com/api/v1
  baseurl_source: declared
  description: Prior authorization requirements, research, and readiness
  name: Backwork Prior Auth API
  slug: backworkhealth-com-prior-auth-api
- baseURL: https://backworkhealth.com/api/v1
  baseurl_source: declared
  description: Reference data (jurisdictions, payers)
  name: Backwork Reference API
  slug: backworkhealth-com-reference-api
- baseURL: https://backworkhealth.com/api/v1
  baseurl_source: declared
  description: Medicare spending and utilization by billing code
  name: Backwork Spending API
  slug: backworkhealth-com-spending-api
- baseURL: https://backworkhealth.com/api/v1
  baseurl_source: declared
  description: Webhook endpoint management and delivery testing
  name: Backwork Webhooks API
  slug: backworkhealth-com-webhooks-api
artifact_total: 57
common:
- group: other
  href: https://artifacts.apis.io/backworkhealth-com/capabilities/backworkhealth-com-capability-edges.yml
  title: Backwork Business Capability Map
  type: CapabilityMap
  url: capabilities/backworkhealth-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/backworkhealth-com/agentic-access/backworkhealth-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/backworkhealth-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/backworkhealth-com/rate-limits/backworkhealth-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/backworkhealth-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/backworkhealth-com/plans/backworkhealth-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/backworkhealth-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/backworkhealth-com/rules/backworkhealth-com-rules.yml
  title: ''
  type: Spectral
  url: rules/backworkhealth-com-rules.yml
- group: design
  href: https://artifacts.apis.io/backworkhealth-com/json-ld/backworkhealth-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/backworkhealth-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/backworkhealth-com/vocabulary/backworkhealth-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/backworkhealth-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/backworkhealth-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/backworkhealth-com/data-model/backworkhealth-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/backworkhealth-com-data-model.yml
- group: start
  href: https://artifacts.apis.io/backworkhealth-com/sandbox/backworkhealth-com-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/backworkhealth-com-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/backworkhealth-com/authentication/backworkhealth-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/backworkhealth-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/backworkhealth-com/errors/backworkhealth-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/backworkhealth-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/backworkhealth-com/conformance/backworkhealth-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/backworkhealth-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/backworkhealth-com/llms/backworkhealth-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/backworkhealth-com-llms.txt
- group: build
  href: https://artifacts.apis.io/backworkhealth-com/mcp/backworkhealth-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/backworkhealth-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/backworkhealth-com/mcp/backworkhealth-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/backworkhealth-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/backworkhealth-com/well-known/backworkhealth-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/backworkhealth-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/backworkhealth-com/hosts/backworkhealth-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/backworkhealth-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/backworkhealth-com/vendors/backworkhealth-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/backworkhealth-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://backworkhealth.com/terms
- group: operate
  title: ''
  type: Support
  url: https://backworkhealth.com/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://backworkhealth.com/privacy
- group: start
  title: ''
  type: SignUp
  url: https://backworkhealth.com/sign-up
- group: start
  title: ''
  type: GettingStarted
  url: https://backworkhealth.com/docs/quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://developers.backworkhealth.com/
- group: docs
  title: ''
  type: APIReference
  url: https://developers.backworkhealth.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/backworkhealth-com/security/backworkhealth-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/backworkhealth-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://backworkhealth.com/
- group: commercial
  href: https://artifacts.apis.io/backworkhealth-com/terms/backworkhealth-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/backworkhealth-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/backworkhealth-com/privacy/backworkhealth-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/backworkhealth-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/backworkhealth-com/eligibility/backworkhealth-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/backworkhealth-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/backworkhealth-com/ai-preferences/backworkhealth-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/backworkhealth-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/backworkhealth-com/data-license/backworkhealth-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/backworkhealth-com-data-license.yml
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://backworkhealth.com/openapi.json
  - status: 401
    url: https://backworkhealth.com/mcp
  - status: 200
    url: https://backworkhealth.com/
  reason: partner-login
  state: gated
created: '2026-11-02'
description: Backwork provides a research platform for Medicare and commercial payer coverage policies, prior authorization requirements, and policy changes. It helps billing, revenue cycle, and compliance teams locate documentation requirements, compare policy evidence, and verify coverage details without exposing patient information.
finops:
- has_sources: true
  method: derived
  name: Backwork Finops
  primary_unit: ''
  service_category: ''
  slug: backworkhealth-com-finops
  template: true
image: https://backworkhealth.com/_next/image?url=%2F_next%2Fstatic%2Fimmutable%2Fmedia%2Fbackwork-policy-research.3mz42ok1pl178.png&w=3840&q=90
json_schemas:
- name: AgentCheckCoverageInput
  property_count: 3
  slug: backworkhealth-com-agent-check-coverage-input
- name: AgentCheckUpdatesInput
  property_count: 5
  slug: backworkhealth-com-agent-check-updates-input
- name: AgentFindPoliciesInput
  property_count: 5
  slug: backworkhealth-com-agent-find-policies-input
- name: AgentToolInvocationMeta
  property_count: 6
  slug: backworkhealth-com-agent-tool-invocation-meta
- name: AgentToolManifest
  property_count: 5
  slug: backworkhealth-com-agent-tool-manifest
- name: AgentValidateClaimInput
  property_count: 13
  slug: backworkhealth-com-agent-validate-claim-input
- name: Attributions
  property_count: 6
  slug: backworkhealth-com-attributions
- name: CertifiedDecisionResponseMeta
  property_count: 18
  slug: backworkhealth-com-certified-decision-response-meta
- name: CertifiedDecision
  property_count: 13
  slug: backworkhealth-com-certified-decision
- name: ClaimValidationResult
  property_count: 23
  slug: backworkhealth-com-claim-validation-result
- name: CodeLookupData
  property_count: 14
  slug: backworkhealth-com-code-lookup-data
- name: CodeSpendingData
  property_count: 7
  slug: backworkhealth-com-code-spending-data
- name: ComplianceAckRequest
  property_count: 2
  slug: backworkhealth-com-compliance-ack-request
- name: ComplianceBulkAckRequest
  property_count: 2
  slug: backworkhealth-com-compliance-bulk-ack-request
- name: ComplianceBulkAck
  property_count: 4
  slug: backworkhealth-com-compliance-bulk-ack
- name: ComplianceStats
  property_count: 5
  slug: backworkhealth-com-compliance-stats
- name: CoverageEvaluation
  property_count: 10
  slug: backworkhealth-com-coverage-evaluation
- name: CreatedWebhookEndpoint
  property_count: 6
  slug: backworkhealth-com-created-webhook-endpoint
- name: CriteriaSearchResult
  property_count: 16
  slug: backworkhealth-com-criteria-search-result
- name: DrugFormularyEvidence
  property_count: 17
  slug: backworkhealth-com-drug-formulary-evidence
- name: Health
  property_count: 4
  slug: backworkhealth-com-health
- name: Jurisdiction
  property_count: 7
  slug: backworkhealth-com-jurisdiction
- name: PaginationMeta
  property_count: 3
  slug: backworkhealth-com-pagination-meta
- name: PolicyDetail
  property_count: 36
  slug: backworkhealth-com-policy-detail
- name: PolicyListItem
  property_count: 23
  slug: backworkhealth-com-policy-list-item
- name: PriorAuthCheck
  property_count: 19
  slug: backworkhealth-com-prior-auth-check
- name: ResponseMeta
  property_count: 2
  slug: backworkhealth-com-response-meta
- name: UnreviewedChange
  property_count: 8
  slug: backworkhealth-com-unreviewed-change
- name: WebhookEndpoint
  property_count: 7
  slug: backworkhealth-com-webhook-endpoint
- name: WebhookTestDelivery
  property_count: 7
  slug: backworkhealth-com-webhook-test-delivery
jsonld:
- class_count: 71
  name: Backworkhealth Com Context
  property_count: 302
  slug: backworkhealth-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at backworkhealth.com requiring an API key.
  name: Backwork MCP Server
  slug: backworkhealth-com-mcp-yml
modified: '2026-11-02'
name: Backwork
nav: Providers
network: true
overview: 'Backwork publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Agent Tools API, Certified Releases API, Claims API, and 10 more. Tagged areas include Healthcare, Insurance, Policy, Medicare, and Compliance.


  The Backwork catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Backwork''s developer surface includes sandbox, authentication, support, signup flow, getting-started guide, documentation, API reference, and 26 more developer resources.'
plans:
- name: Backwork Plans Pricing
  plan_count: 3
  slug: backworkhealth-com-plans-pricing
random_paper: 6
rate_limits:
- limit_count: 4
  name: Backwork Rate Limits
  slug: backworkhealth-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 111
  extends:
  - spectral:oas
  name: Backwork API Rules
  rule_count: 70
  severity_counts:
    error: 55
    hint: 0
    info: 4
    warn: 11
  slug: backworkhealth-com-rules
score:
  band: strong
  composite: 55.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.33
      facet: regulatory
      mean: 16.6
      score: 18.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 55.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 55.41
  coverage:
    artifact_dirs: 42
    catalog_earned: 86.8
    catalog_earned_first_party: 24.0
    catalog_gap: 28.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 62.8
    contract_governance: 22.0
    contract_quality: 76.2
    developer_ergonomics: 51.6
    discoverability: 75.0
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 55.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 13
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 18.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Backwork Authentication
  slug: backworkhealth-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Backwork Domain Security
  slug: backworkhealth-com-domain-security
  summary_line: TLSv1.3 · HSTS
skill_count: 5
skills:
- name: acknowledge-policy-change
  slug: backworkhealth-com-acknowledge-policy-change
  url: https://artifacts.apis.io/backworkhealth-com/skills/backworkhealth-com-acknowledge-policy-change.md
- name: check-coverage
  slug: backworkhealth-com-check-coverage
  url: https://artifacts.apis.io/backworkhealth-com/skills/backworkhealth-com-check-coverage.md
- name: check-updates
  slug: backworkhealth-com-check-updates
  url: https://artifacts.apis.io/backworkhealth-com/skills/backworkhealth-com-check-updates.md
- name: find-policies
  slug: backworkhealth-com-find-policies
  url: https://artifacts.apis.io/backworkhealth-com/skills/backworkhealth-com-find-policies.md
- name: validate-claim
  slug: backworkhealth-com-validate-claim
  url: https://artifacts.apis.io/backworkhealth-com/skills/backworkhealth-com-validate-claim.md
slug: backworkhealth-com
tags:
- Healthcare
- Insurance
- Policy
- Medicare
- Compliance
website: https://backworkhealth.com/
---
