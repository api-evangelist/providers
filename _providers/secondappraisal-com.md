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
  band: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: false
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
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: full
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 56.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 16
  human_in_the_loop: 0
  name: Second Appraisal Agentic Access
  operation_count: 35
  slug: secondappraisal-com-agentic-access
  summary_line: 35 operations · 16 acting
api_count: 1
apis:
- baseURL: https://secondappraisal.com
  baseurl_source: declared
  description: Your funnel, outcomes and spend.
  name: Second Appraisal Analytics API
  slug: secondappraisal-com-analytics-api
- baseURL: https://secondappraisal.com
  baseurl_source: declared
  description: 'The key making the call: what it is, what it may do and when it expires; and a signed credential''s activation.'
  name: Second Appraisal Credentials API
  slug: secondappraisal-com-credentials-api
- baseURL: https://secondappraisal.com
  baseurl_source: declared
  description: This document.
  name: Second Appraisal Document API
  slug: secondappraisal-com-document-api
- baseURL: https://secondappraisal.com
  baseurl_source: declared
  description: What happened to your referrals and enrollments, for polling instead of, or beside, webhooks.
  name: Second Appraisal Events API
  slug: secondappraisal-com-events-api
- baseURL: https://secondappraisal.com
  baseurl_source: declared
  description: 'Total Loss Appraisal Support (TLAS): the vehicles you enroll, the consultations drawn against them and your monthly statements. TLAS is not insurance: nothing is paid to a member and no result is prom'
  name: Second Appraisal Plans API
  slug: secondappraisal-com-plans-api
- baseURL: https://secondappraisal.com
  baseurl_source: declared
  description: Refer a borrower, follow the referral, edit or cancel it.
  name: Second Appraisal Referrals API
  slug: secondappraisal-com-referrals-api
artifact_total: 22
asyncapis:
- description: ''
  name: Secondappraisal Com Webhooks
  slug: secondappraisal-com-webhooks
common:
- group: other
  href: https://artifacts.apis.io/secondappraisal-com/capabilities/secondappraisal-com-capability-edges.yml
  title: Second Appraisal Business Capability Map
  type: CapabilityMap
  url: capabilities/secondappraisal-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/secondappraisal-com/agentic-access/secondappraisal-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/secondappraisal-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/secondappraisal-com/rate-limits/secondappraisal-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/secondappraisal-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/secondappraisal-com/plans/secondappraisal-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/secondappraisal-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/secondappraisal-com/rules/secondappraisal-com-rules.yml
  title: ''
  type: Spectral
  url: rules/secondappraisal-com-rules.yml
- group: design
  href: https://artifacts.apis.io/secondappraisal-com/json-ld/secondappraisal-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/secondappraisal-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/secondappraisal-com/vocabulary/secondappraisal-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/secondappraisal-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/secondappraisal-com/asyncapi/secondappraisal-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/secondappraisal-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/secondappraisal-com/data-model/secondappraisal-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/secondappraisal-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/secondappraisal-com/changelog/secondappraisal-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/secondappraisal-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/secondappraisal-com/conventions/secondappraisal-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/secondappraisal-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/secondappraisal-com/conventions/secondappraisal-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/secondappraisal-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/secondappraisal-com/security/secondappraisal-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/secondappraisal-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/secondappraisal-com/authentication/secondappraisal-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/secondappraisal-com-authentication.yml
- group: operate
  href: https://artifacts.apis.io/secondappraisal-com/lifecycle/secondappraisal-com-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/secondappraisal-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/secondappraisal-com/lifecycle/secondappraisal-com-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/secondappraisal-com-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/secondappraisal-com/errors/secondappraisal-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/secondappraisal-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/secondappraisal-com/conformance/secondappraisal-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/secondappraisal-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/secondappraisal-com/llms/secondappraisal-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/secondappraisal-com-llms.txt
- group: other
  href: https://artifacts.apis.io/secondappraisal-com/a2a/secondappraisal-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/secondappraisal-com-a2a.yml
- group: build
  href: https://artifacts.apis.io/secondappraisal-com/mcp/secondappraisal-com-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/secondappraisal-com-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/secondappraisal-com/mcp/secondappraisal-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/secondappraisal-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/secondappraisal-com/well-known/secondappraisal-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/secondappraisal-com-security.txt
- group: auth
  href: https://artifacts.apis.io/secondappraisal-com/well-known/secondappraisal-com-partner-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/secondappraisal-com-partner-security.txt
- group: auth
  href: https://artifacts.apis.io/secondappraisal-com/well-known/secondappraisal-com-dev-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/secondappraisal-com-dev-security.txt
- group: auth
  href: https://artifacts.apis.io/secondappraisal-com/well-known/secondappraisal-com-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/secondappraisal-com-app-security.txt
- group: agent
  href: https://artifacts.apis.io/secondappraisal-com/well-known/secondappraisal-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/secondappraisal-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/secondappraisal-com/hosts/secondappraisal-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/secondappraisal-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/secondappraisal-com/vendors/secondappraisal-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/secondappraisal-com-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.secondappraisal.com/
- group: company
  title: ''
  type: Newsroom
  url: https://secondappraisal.com/press
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/SecondAppraisal
- group: auth
  href: https://artifacts.apis.io/secondappraisal-com/security/secondappraisal-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/secondappraisal-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/secondappraisal-com/security/secondappraisal-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/secondappraisal-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://secondappraisal.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://secondappraisal.com/developers
- group: docs
  title: ''
  type: Documentation
  url: https://secondappraisal.com/guides
- group: docs
  title: ''
  type: APIReference
  url: https://secondappraisal.com/developers/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://secondappraisal.com/developers/quickstart
- group: company
  title: ''
  type: Blog
  url: https://secondappraisal.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://secondappraisal.com/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://secondappraisal.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://secondappraisal.com/terms
- group: start
  title: ''
  type: SignUp
  url: https://secondappraisal.com/start
- group: start
  title: ''
  type: Login
  url: https://secondappraisal.com/login
created: '2026-11-23'
description: Second Appraisal provides independent vehicle appraisal services for total‑loss insurance claims. When an insurer’s offer undervalues a totaled vehicle, Second Appraisal appraises the loss and helps owners secure a higher settlement, typically increasing payouts by thousands of dollars. The company operates across 39+ U.S. states, offers a flat $495 fee, and delivers free consultations without requiring credit cards or accounts.
image: https://secondappraisal.com/opengraph-image?54363b80d1614274
json_schemas:
- name: AnalyticsReport
  property_count: 8
  slug: secondappraisal-com-analytics-report
- name: ApiKeyIntrospection
  property_count: 10
  slug: secondappraisal-com-api-key-introspection
- name: PlanEnrollment
  property_count: 18
  slug: secondappraisal-com-plan-enrollment
- name: ReferralCreateInput
  property_count: 28
  slug: secondappraisal-com-referral-create-input
- name: ReferralDetail
  property_count: 27
  slug: secondappraisal-com-referral-detail
- name: SignatureCheckResult
  property_count: 5
  slug: secondappraisal-com-signature-check-result
jsonld:
- class_count: 83
  name: Secondappraisal Com Context
  property_count: 256
  slug: secondappraisal-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at secondappraisal.com requiring an API key.
  name: Second Appraisal MCP Server
  slug: secondappraisal-com-mcp-yml
modified: '2026-11-23'
name: Second Appraisal
nav: Providers
network: true
overview: 'Second Appraisal publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Analytics API, Credentials API, Document API, and 3 more. Tagged areas include Insurance, Vehicle Appraisal, Auto Claims, Financial Services, and United States.


  The Second Appraisal catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Second Appraisal''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, engineering blog, pricing, and 38 more developer resources.'
plans:
- name: Second Appraisal Plans Pricing
  plan_count: 2
  slug: secondappraisal-com-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 3
  name: Second Appraisal Rate Limits
  slug: secondappraisal-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 103
  extends:
  - spectral:oas
  name: Second Appraisal API Rules
  rule_count: 62
  severity_counts:
    error: 51
    hint: 0
    info: 2
    warn: 9
  slug: secondappraisal-com-rules
score:
  band: strong
  composite: 63.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.83
      facet: regulatory
      mean: 16.6
      score: 28.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 61.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.96
  coverage:
    artifact_dirs: 28
    catalog_earned: 82.8
    catalog_earned_first_party: 20.0
    catalog_gap: 32.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 74.0
    developer_ergonomics: 51.2
    discoverability: 86.7
    operational_transparency: 85.7
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 63.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 28.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Second Appraisal Authentication
  slug: secondappraisal-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Second Appraisal Domain Security
  slug: secondappraisal-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Second Appraisal Vulnerability Disclosure
  slug: secondappraisal-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: secondappraisal-com
tags:
- Insurance
- Vehicle Appraisal
- Auto Claims
- Financial Services
- United States
website: https://secondappraisal.com/
---
