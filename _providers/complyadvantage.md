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
  - scopes
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: derived
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: verified
    markdown_negotiation: na
    mcp_server: platform
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    pagination_ratio: paginated
    protected_resource_metadata: false
    rate_limit_signal: documented
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 48.2
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 93
  human_in_the_loop: 1
  name: ComplyAdvantage Agentic Access
  operation_count: 184
  slug: complyadvantage-agentic-access
  summary_line: 184 operations · 93 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.complyadvantage.com
  baseurl_source: declared
  description: Comments, tags, assignment, and match status workflow on searches.
  name: ComplyAdvantage Case Management API
  slug: complyadvantage-case-management-api
- baseURL: https://api.complyadvantage.com
  baseurl_source: declared
  description: Ongoing monitoring of searches, change differences, and acknowledgement.
  name: ComplyAdvantage Monitored Searches API
  slug: complyadvantage-monitored-searches-api
- baseURL: https://api.complyadvantage.com
  baseurl_source: declared
  description: Create and manage AML screening searches against sanctions, PEP, warning, and adverse media data.
  name: ComplyAdvantage Searches API
  slug: complyadvantage-searches-api
- baseURL: https://api.complyadvantage.com
  baseurl_source: declared
  description: Users on your ComplyAdvantage account.
  name: ComplyAdvantage Users API
  slug: complyadvantage-users-api
- baseURL: https://api.mesh.complyadvantage.com
  baseurl_source: declared
  description: The Accounts API from ComplyAdvantage — 2 operation(s) for accounts.
  name: ComplyAdvantage Accounts API
  slug: complyadvantage-accounts-api
- baseURL: https://api.mesh.complyadvantage.com
  baseurl_source: declared
  description: The Alerts & Risks API from ComplyAdvantage — 8 operation(s) for alerts & risks.
  name: ComplyAdvantage Alerts & Risks API
  slug: complyadvantage-alerts-risks-api
- baseURL: https://api.mesh.complyadvantage.com
  baseurl_source: declared
  description: The Audit API from ComplyAdvantage — 6 operation(s) for audit.
  name: ComplyAdvantage Audit API
  slug: complyadvantage-audit-api
- baseURL: https://api.mesh.complyadvantage.com
  baseurl_source: declared
  description: The Authentication API from ComplyAdvantage — 2 operation(s) for authentication.
  name: ComplyAdvantage Authentication API
  slug: complyadvantage-authentication-api
- baseURL: https://api.mesh.complyadvantage.com
  baseurl_source: declared
  description: The Batch Processing API from ComplyAdvantage — 3 operation(s) for batch processing.
  name: ComplyAdvantage Batch Processing API
  slug: complyadvantage-batch-processing-api
- baseURL: https://api.mesh.complyadvantage.com
  baseurl_source: declared
  description: The Case Workflows API from ComplyAdvantage — 3 operation(s) for case workflows.
  name: ComplyAdvantage Case Workflows API
  slug: complyadvantage-case-workflows-api
- baseURL: https://api.mesh.complyadvantage.com
  baseurl_source: declared
  description: The Cases API from ComplyAdvantage — 12 operation(s) for cases.
  name: ComplyAdvantage Cases API
  slug: complyadvantage-cases-api
- baseURL: https://api.mesh.complyadvantage.com
  baseurl_source: declared
  description: The Clients API from ComplyAdvantage — 3 operation(s) for clients.
  name: ComplyAdvantage Clients API
  slug: complyadvantage-clients-api
- baseURL: https://api.mesh.complyadvantage.com
  baseurl_source: declared
  description: The Custom Fields API from ComplyAdvantage — 2 operation(s) for custom fields.
  name: ComplyAdvantage Custom Fields API
  slug: complyadvantage-custom-fields-api
- baseURL: https://api.mesh.complyadvantage.com
  baseurl_source: declared
  description: The Custom Lists API from ComplyAdvantage — 6 operation(s) for custom lists.
  name: ComplyAdvantage Custom Lists API
  slug: complyadvantage-custom-lists-api
- baseURL: https://api.mesh.complyadvantage.com
  baseurl_source: declared
  description: The Customers API from ComplyAdvantage — 13 operation(s) for customers.
  name: ComplyAdvantage Customers API
  slug: complyadvantage-customers-api
- baseURL: https://api.mesh.complyadvantage.com
  baseurl_source: declared
  description: The Email Configurations API from ComplyAdvantage — 3 operation(s) for email configurations.
  name: ComplyAdvantage Email Configurations API
  slug: complyadvantage-email-configurations-api
- baseURL: https://api.mesh.complyadvantage.com
  baseurl_source: declared
  description: The Enrichment API from ComplyAdvantage — 10 operation(s) for enrichment.
  name: ComplyAdvantage Enrichment API
  slug: complyadvantage-enrichment-api
- baseURL: https://api.mesh.complyadvantage.com
  baseurl_source: declared
  description: The Exports API from ComplyAdvantage — 3 operation(s) for exports.
  name: ComplyAdvantage Exports API
  slug: complyadvantage-exports-api
- baseURL: https://api.mesh.complyadvantage.com
  baseurl_source: declared
  description: The IAM API from ComplyAdvantage — 5 operation(s) for iam.
  name: ComplyAdvantage IAM API
  slug: complyadvantage-iam-api
- baseURL: https://api.mesh.complyadvantage.com
  baseurl_source: declared
  description: The Labels API from ComplyAdvantage — 3 operation(s) for labels.
  name: ComplyAdvantage Labels API
  slug: complyadvantage-labels-api
- baseURL: https://api.mesh.complyadvantage.com
  baseurl_source: declared
  description: The Onboarding API from ComplyAdvantage — 3 operation(s) for onboarding.
  name: ComplyAdvantage Onboarding API
  slug: complyadvantage-onboarding-api
- baseURL: https://api.mesh.complyadvantage.com
  baseurl_source: declared
  description: The Payment Screening API from ComplyAdvantage — 7 operation(s) for payment screening.
  name: ComplyAdvantage Payment Screening API
  slug: complyadvantage-payment-screening-api
- baseURL: https://api.mesh.complyadvantage.com
  baseurl_source: declared
  description: The Regulatory Reporting API from ComplyAdvantage — 4 operation(s) for regulatory reporting.
  name: ComplyAdvantage Regulatory Reporting API
  slug: complyadvantage-regulatory-reporting-api
- baseURL: https://api.mesh.complyadvantage.com
  baseurl_source: declared
  description: The Screening Configurations API from ComplyAdvantage — 4 operation(s) for screening configurations.
  name: ComplyAdvantage Screening Configurations API
  slug: complyadvantage-screening-configurations-api
- baseURL: https://api.mesh.complyadvantage.com
  baseurl_source: declared
  description: The Transactions API from ComplyAdvantage — 10 operation(s) for transactions.
  name: ComplyAdvantage Transactions API
  slug: complyadvantage-transactions-api
- baseURL: https://api.mesh.complyadvantage.com
  baseurl_source: declared
  description: The Webhooks API from ComplyAdvantage — 3 operation(s) for webhooks.
  name: ComplyAdvantage Webhooks API
  slug: complyadvantage-webhooks-api
artifact_total: 47
asyncapis:
- description: ''
  name: Complyadvantage Webhooks
  slug: complyadvantage-webhooks
collections:
- collection_type: open
  name: ComplyAdvantage Case Management API
  slug: open-complyadvantage-case-management-api
- collection_type: open
  name: ComplyAdvantage Case Management Monitored Searches API
  slug: open-complyadvantage-monitored-searches-api
- collection_type: open
  name: ComplyAdvantage Case Management Searches API
  slug: open-complyadvantage-searches-api
- collection_type: open
  name: ComplyAdvantage Case Management Users API
  slug: open-complyadvantage-users-api
- collection_type: open
  name: ComplyAdvantage API
  slug: open-complyadvantage
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://complyadvantage.com/feed/
- group: other
  href: https://artifacts.apis.io/complyadvantage/capabilities/complyadvantage-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/complyadvantage-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/complyadvantage/agentic-access/complyadvantage-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/complyadvantage-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/complyadvantage/security/complyadvantage-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/complyadvantage-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/complyadvantage/authentication/complyadvantage-authentication.yml
  title: ''
  type: Authentication
  url: authentication/complyadvantage-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/complyadvantage
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/complyadvantage
- group: company
  title: ''
  type: Website
  url: https://complyadvantage.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.complyadvantage.com
- group: commercial
  title: ''
  type: Pricing
  url: https://complyadvantage.com/pricing/
- group: commercial
  href: https://artifacts.apis.io/complyadvantage/plans/complyadvantage-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/complyadvantage-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/complyadvantage/rate-limits/complyadvantage-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/complyadvantage-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/complyadvantage/finops/complyadvantage-finops.yml
  title: ''
  type: FinOps
  url: finops/complyadvantage-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://complyadvantage.com/insights/
- group: docs
  href: https://artifacts.apis.io/complyadvantage/openapi/complyadvantage-mesh-api-openapi.json
  title: ''
  type: OpenAPI
  url: openapi/complyadvantage-mesh-api-openapi.json
- group: build
  href: https://artifacts.apis.io/complyadvantage/packages/complyadvantage-packages.yml
  title: ''
  type: Packages
  url: packages/complyadvantage-packages.yml
- group: build
  href: https://artifacts.apis.io/complyadvantage/packages/complyadvantage-packages.yml
  title: ''
  type: SDKs
  url: packages/complyadvantage-packages.yml
- group: agent
  href: https://artifacts.apis.io/complyadvantage/well-known/complyadvantage-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/complyadvantage-well-known.yml
- group: other
  href: https://artifacts.apis.io/complyadvantage/well-known/complyadvantage-api-catalog.json
  title: ''
  type: APICatalog
  url: well-known/complyadvantage-api-catalog.json
- group: agent
  href: https://artifacts.apis.io/complyadvantage/mcp/complyadvantage-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/complyadvantage-mcp.yml
- group: build
  href: https://artifacts.apis.io/complyadvantage/mcp/complyadvantage-tool-crosswalk.yml
  title: ''
  type: ToolCrosswalk
  url: mcp/complyadvantage-tool-crosswalk.yml
- group: agent
  href: https://artifacts.apis.io/complyadvantage/llms/complyadvantage-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/complyadvantage-llms.txt
- group: other
  href: https://artifacts.apis.io/complyadvantage/overlays/complyadvantage-mesh-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/complyadvantage-mesh-api-overlay.yaml
- group: design
  href: https://artifacts.apis.io/complyadvantage/conformance/complyadvantage-conformance.yml
  title: ''
  type: Conformance
  url: conformance/complyadvantage-conformance.yml
- group: design
  href: https://artifacts.apis.io/complyadvantage/errors/complyadvantage-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/complyadvantage-problem-types.yml
- group: design
  href: https://artifacts.apis.io/complyadvantage/lifecycle/complyadvantage-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/complyadvantage-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/complyadvantage/lifecycle/complyadvantage-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/complyadvantage-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/complyadvantage/scopes/complyadvantage-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/complyadvantage-scopes.yml
- group: design
  href: https://artifacts.apis.io/complyadvantage/conventions/complyadvantage-conventions.yml
  title: ''
  type: Conventions
  url: conventions/complyadvantage-conventions.yml
- group: design
  href: https://artifacts.apis.io/complyadvantage/conventions/complyadvantage-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/complyadvantage-conventions.yml
- group: design
  href: https://artifacts.apis.io/complyadvantage/data-model/complyadvantage-data-model.yml
  title: ''
  type: DataModel
  url: data-model/complyadvantage-data-model.yml
- group: design
  href: https://artifacts.apis.io/complyadvantage/asyncapi/complyadvantage-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/complyadvantage-webhooks.yml
- group: agent
  href: https://artifacts.apis.io/complyadvantage/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/teamcomplyadvantage/workspace/complyadvantage/collection/37100431-42eb1f77-1374-485d-999c-f2bea24f2bec
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.mesh.complyadvantage.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.mesh.complyadvantage.com/reference/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.mesh.complyadvantage.com/docs/getting-started
- group: operate
  title: ''
  type: Support
  url: https://support.complyadvantage.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://complyadvantage.com/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://complyadvantage.com/privacy-notice/
- group: start
  title: ''
  type: SignUp
  url: https://complyadvantage.com/starter-plan/
- group: start
  title: ''
  type: Login
  url: https://mesh.complyadvantage.com/
- group: commercial
  href: https://artifacts.apis.io/complyadvantage/terms/complyadvantage-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/complyadvantage-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/complyadvantage/privacy/complyadvantage-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/complyadvantage-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/complyadvantage/eligibility/complyadvantage-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/complyadvantage-eligibility.yml
created: '2026-07-11'
description: ComplyAdvantage provides AI-driven anti-money laundering (AML) and financial crime risk detection - screening people and companies against sanctions and watchlists, politically exposed persons (PEPs and RCAs), and adverse media, with ongoing monitoring that alerts you when a customer's risk profile changes. The REST API (api.complyadvantage.com, with US and APAC regional bases) exposes searches, monitored searches, case management, comments, tags, and users with api-key auth, plus webhooks for match and monitoring updates. The newer Mesh platform API adds customer lifecycle screening, cases and alerts, transaction monitoring, and fraud detection workflows. Used by banks, fintechs, payments, and crypto firms for KYC/AML compliance, sanctions screening, and fraud prevention.
finops:
- has_sources: true
  method: derived
  name: ComplyAdvantage Finops
  primary_unit: monitored entities
  service_category: ''
  slug: complyadvantage-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/complyadvantage.png
layout: provider
mcp_servers:
- description: 'ComplyAdvantage serves a live, anonymous, remote MCP server from its own Mesh documentation host. It is a spec-introspection server rather than a business-capability server: the four tools let an agen'
  name: ComplyAdvantage Mesh Documentation MCP Server
  slug: complyadvantage-mesh-documentation-mcp-server
modified: '2026-10-06'
name: ComplyAdvantage
nav: Providers
network: true
overview: 'ComplyAdvantage publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 26 APIs, including Case Management API, Monitored Searches API, Searches API, and 23 more. Tagged areas include AML, Fraud Prevention, Sanctions Screening, Compliance, and PEP Screening.


  The ComplyAdvantage catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  ComplyAdvantage''s developer surface includes authentication, documentation, pricing, engineering blog, API reference, getting-started guide, support, and 38 more developer resources.'
plans:
- name: ComplyAdvantage Plans Pricing
  plan_count: 3
  slug: complyadvantage-plans-pricing
- name: ComplyAdvantage Price Estimates
  plan_count: 0
  slug: complyadvantage-price-estimates
random_paper: 13
rate_limits:
- limit_count: 4
  name: ComplyAdvantage Rate Limits
  slug: complyadvantage-rate-limits
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: ComplyAdvantage API Rules
  rule_count: 58
  severity_counts:
    error: 35
    hint: 0
    info: 3
    warn: 20
  slug: complyadvantage-rules
scopes:
- name: ComplyAdvantage Scopes
  scope_count: 0
  slug: complyadvantage-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: exemplar
  composite: 67.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.99
      facet: regulatory
      mean: 15.1
      score: 28.4
      weight: 0.15
    - against: peer mean
      contribution: 2.62
      facet: upsert
      mean: 7.06
      score: 33.3
      weight: 0.1
    base: 62.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 67.39
  coverage:
    artifact_dirs: 37
    catalog_earned: 68.5
    catalog_earned_first_party: 24.0
    catalog_gap: 46.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 78.7
    contract_governance: 31.8
    contract_quality: 59.3
    developer_ergonomics: 68.5
    discoverability: 85.0
    operational_transparency: 47.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 67.4
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 26
    mcp: first-party
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.4
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 33.3
screenshot: https://apis.io/screenshots/complyadvantage/complyadvantage-2026-07-25T210154.png
security:
- kind: authentication
  name: ComplyAdvantage Authentication
  slug: complyadvantage-authentication
  summary_line: oauth2-client-credentials/http-bearer/apiKey · 3 schemes
- kind: domain-security
  name: ComplyAdvantage Domain Security
  slug: complyadvantage-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 5
skills:
- name: complyadvantage-monitor-and-rescreen-customers
  slug: complyadvantage-monitor-and-rescreen-customers
- name: complyadvantage-onboard-and-screen-a-customer
  slug: complyadvantage-onboard-and-screen-a-customer
- name: complyadvantage-receive-and-verify-webhooks
  slug: complyadvantage-receive-and-verify-webhooks
- name: complyadvantage-screen-and-review-a-transaction
  slug: complyadvantage-screen-and-review-a-transaction
- name: complyadvantage-triage-a-screening-case
  slug: complyadvantage-triage-a-screening-case
slug: complyadvantage
tags:
- AML
- Fraud Prevention
- Sanctions Screening
- Compliance
- PEP Screening
- Adverse Media
- KYC
- Watchlist
- Transaction Monitoring
- Financial Crime
- RegTech
website: https://complyadvantage.com
---
