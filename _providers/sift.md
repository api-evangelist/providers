---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 51.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 13
  human_in_the_loop: 0
  name: Sift Agentic Access
  operation_count: 20
  slug: sift-agentic-access
  summary_line: 20 operations · 13 acting
api_count: 1
apis:
- baseURL: https://api.sift.com
  baseurl_source: declared
  description: Apply and retrieve decisions against users, orders, sessions, and content.
  name: Sift Decisions API
  slug: sift-decisions-api
- baseURL: https://api.sift.com
  baseurl_source: declared
  description: Stream user activity to Sift's machine learning models.
  name: Sift Events API
  slug: sift-events-api
- baseURL: https://api.sift.com
  baseurl_source: declared
  description: Legacy API for labeling users to train models.
  name: Sift Labels API
  slug: sift-labels-api
- baseURL: https://api.sift.com
  baseurl_source: declared
  description: Manage sub-merchant profiles for payment service providers.
  name: Sift PSP Merchant Management API
  slug: sift-psp-merchant-management-api
- baseURL: https://api.sift.com
  baseurl_source: declared
  description: Retrieve real-time Sift Scores per abuse type.
  name: Sift Score API
  slug: sift-score-api
- baseURL: https://api.sift.com
  baseurl_source: declared
  description: One-time passcode (OTP) step-up verification.
  name: Sift Verification API
  slug: sift-verification-api
- baseURL: https://api.sift.com
  baseurl_source: declared
  description: Retrieve the status and results of Sift Workflow runs.
  name: Sift Workflows API
  slug: sift-workflows-api
artifact_total: 40
collections:
- collection_type: open
  name: Sift Decisions API
  slug: open-sift-decisions-api
- collection_type: open
  name: Sift Decisions Events API
  slug: open-sift-events-api
- collection_type: open
  name: Sift Decisions Labels API
  slug: open-sift-labels-api
- collection_type: open
  name: Sift Decisions PSP Merchant Management API
  slug: open-sift-psp-merchant-management-api
- collection_type: open
  name: Sift Decisions Score API
  slug: open-sift-score-api
- collection_type: open
  name: Sift Decisions Verification API
  slug: open-sift-verification-api
- collection_type: open
  name: Sift Decisions Workflows API
  slug: open-sift-workflows-api
- collection_type: open
  name: Sift API
  slug: open-sift
common:
- group: commercial
  title: ''
  type: TermsOfService
  url: https://community.sift.com/site/terms
- group: design
  href: https://artifacts.apis.io/sift/rules/sift-rules.yml
  title: ''
  type: Spectral
  url: rules/sift-rules.yml
- group: design
  href: https://artifacts.apis.io/sift/json-ld/sift-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/sift-context.jsonld
- group: design
  href: https://artifacts.apis.io/sift/vocabulary/sift-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/sift-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/sift/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/sift/data-model/sift-data-model.yml
  title: ''
  type: DataModel
  url: data-model/sift-data-model.yml
- group: design
  href: https://artifacts.apis.io/sift/errors/sift-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/sift-problem-types.yml
- group: design
  href: https://artifacts.apis.io/sift/conformance/sift-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sift-conformance.yml
- group: agent
  href: https://artifacts.apis.io/sift/llms/sift-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sift-llms.txt
- group: agent
  href: https://artifacts.apis.io/sift/mcp/sift-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/sift-mcp.yml
- group: agent
  href: https://artifacts.apis.io/sift/well-known/sift-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sift-well-known.yml
- group: other
  href: https://artifacts.apis.io/sift/hosts/sift-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sift-hosts.yml
- group: build
  href: https://artifacts.apis.io/sift/integrations/sift-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/sift-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/sift/vendors/sift-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sift-vendors.yml
- group: build
  href: https://artifacts.apis.io/sift/packages/sift-packages.yml
  title: ''
  type: SDKs
  url: packages/sift-packages.yml
- group: build
  href: https://artifacts.apis.io/sift/packages/sift-packages.yml
  title: ''
  type: Packages
  url: packages/sift-packages.yml
- group: operate
  title: ''
  type: Support
  url: http://support.sift.com
- group: operate
  href: https://status.sift.com/
  title: ''
  type: StatusPage
  url: https://status.sift.com/?_gl=1*1i2xc1z*_gcl_au*MTU1MjA1MDc5Ny4xNzI5MDEwMTg3*_ga*NDU5MTA0MjYwLjE3MjkwMTAxODc.*_ga_R8SV2EK5NZ*MTczMjkxMjI5Ny44NS4xLjE3MzI5MTI3OTguNTkuMC4w
- group: start
  title: ''
  type: SignUp
  url: https://sift.com/resources/onepagers/signup-protection-solution-brief/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sift.com/blog/privacy-rights-api/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.sift.com/
- group: company
  title: ''
  type: Website
  url: https://sift.com
- group: agent
  href: https://artifacts.apis.io/sift/agentic-access/sift-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/sift-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/sift/security/sift-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sift-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/sift/authentication/sift-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sift-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/SiftScience
- group: company
  title: ''
  type: Website
  url: https://sift.com
- group: docs
  title: ''
  type: Documentation
  url: https://developers.sift.com/docs
- group: commercial
  href: https://artifacts.apis.io/sift/plans/sift-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sift-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/sift/rate-limits/sift-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/sift-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/sift/finops/sift-finops.yml
  title: ''
  type: FinOps
  url: finops/sift-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://sift.com/blog
coverage:
  checked: '2026-12-11'
  detail: Documentation pages are HTML without a downloadable OpenAPI/AsyncAPI/GraphQL spec.
  evidence:
  - status: 200
    url: https://developers.sift.com/docs/curl/api-overview
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-07-12'
description: Sift is a digital trust and safety platform that uses machine learning to detect and prevent online fraud and abuse - payment fraud, account takeover, account abuse, content abuse, and promotion abuse. Applications stream user events to the Sift Events API, retrieve real-time risk Sift Scores (0-100) per abuse type, and act on them through the Decisions API, automated Workflows, verification (OTP), and PSP merchant risk management. Sift exposes a documented public REST API over HTTPS at https://api.sift.com with API-key authentication.
finops:
- has_sources: true
  method: generated
  name: Sift Finops
  primary_unit: ''
  service_category: Security and Fraud Prevention
  slug: sift-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/sift.png
json_schemas:
- name: DecisionApplyResponse
  property_count: 3
  slug: sift-decision-apply-response
- name: DecisionList
  property_count: 1
  slug: sift-decision-list
- name: DecisionRequest
  property_count: 5
  slug: sift-decision-request
- name: DecisionStatus
  property_count: 1
  slug: sift-decision-status
- name: EventResponse
  property_count: 5
  slug: sift-event-response
- name: Event
  property_count: 9
  slug: sift-event
- name: Label
  property_count: 6
  slug: sift-label
- name: PspMerchantList
  property_count: 4
  slug: sift-psp-merchant-list
- name: PspMerchant
  property_count: 8
  slug: sift-psp-merchant
- name: ScoreResponse
  property_count: 5
  slug: sift-score-response
- name: VerificationCheckRequest
  property_count: 3
  slug: sift-verification-check-request
- name: VerificationResendRequest
  property_count: 2
  slug: sift-verification-resend-request
- name: VerificationResponse
  property_count: 4
  slug: sift-verification-response
- name: VerificationSendRequest
  property_count: 6
  slug: sift-verification-send-request
- name: WorkflowRun
  property_count: 4
  slug: sift-workflow-run
jsonld:
- class_count: 18
  name: Sift Context
  property_count: 39
  slug: sift-context
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.sift.com over HTTP.
  name: Sift MCP Server
  slug: sift
modified: '2026-07-12'
name: Sift
nav: Providers
network: true
overview: 'Sift publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Decisions API, Events API, Labels API, and 4 more. Tagged areas include Fraud Prevention, Risk Management, Trust and Safety, Machine Learning, and Payment Fraud.


  The Sift catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Sift''s developer surface includes support, signup flow, authentication, documentation, engineering blog, and 27 more developer resources.'
plans:
- name: Sift Plans Pricing
  plan_count: 3
  slug: sift-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 3
  name: Sift Rate Limits
  slug: sift-rate-limits
rules:
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: Sift API Rules
  rule_count: 65
  severity_counts:
    error: 60
    hint: 0
    info: 1
    warn: 4
  slug: sift-rules
score:
  band: developing
  composite: 50.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.83
      facet: regulatory
      mean: 19.5
      score: 25.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 50.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 50.53
  coverage:
    artifact_dirs: 30
    catalog_earned: 68.8
    catalog_earned_first_party: 0.0
    catalog_gap: 46.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 34.0
    contract_governance: 35.6
    contract_quality: 71.4
    developer_ergonomics: 52.9
    discoverability: 75.0
    operational_transparency: 26.2
  previous_composite: 50.4
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 25.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/sift/sift-2026-09-02T155412.png
security:
- kind: authentication
  name: Sift Authentication
  slug: sift-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Sift Domain Security
  slug: sift-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: sift-verification-flow
  slug: sift-verification-flow
  url: https://artifacts.apis.io/sift/skills/sift-verification-flow.md
slug: sift
tags:
- Fraud Prevention
- Risk Management
- Trust and Safety
- Machine Learning
- Payment Fraud
- Account Takeover
- Chargebacks
- Digital Trust
website: https://sift.com
---
