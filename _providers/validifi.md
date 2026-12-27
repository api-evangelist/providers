---
access_model:
  confidence: medium
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 32.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 9
  human_in_the_loop: 0
  name: ValidiFI Agentic Access
  operation_count: 15
  slug: validifi-agentic-access
  summary_line: 15 operations · 9 acting
api_count: 3
apis:
- baseURL: https://prod.ribbit.ai
  baseurl_source: declared
  description: The CONNECT API from ValidiFI, for connect.
  name: ValidiFI CONNECT API
  slug: validifi-connect-api
- baseURL: https://prod.ribbit.ai
  baseurl_source: declared
  description: The Customer API from ValidiFI, for customer.
  name: ValidiFI Customer API
  slug: validifi-customer-api
- baseURL: https://prod.ribbit.ai
  baseurl_source: declared
  description: '<div><div class=''cashflow_flex''><i class=''fas fa-asterisk cashflow_icon_large''style=''color: #a5d699''></i><!--<svg xmlns=''http://www.w3.org/2000/svg''class=''svg-inline--fa fa-asterisk fa-w-16 cashflow_i'
  name: ValidiFI Getting Started API
  slug: validifi-getting-started-api
- baseURL: https://prod.ribbit.ai
  baseurl_source: declared
  description: The INSIGHTS API from ValidiFI, for insights.
  name: ValidiFI INSIGHTS API
  slug: validifi-insights-api
- baseURL: https://prod.ribbit.ai
  baseurl_source: declared
  description: The Reports API from ValidiFI, for reports.
  name: ValidiFI Reports API
  slug: validifi-reports-api
- baseURL: https://prod.ribbit.ai
  baseurl_source: declared
  description: The RiskServices API from ValidiFI, for riskservices.
  name: ValidiFI Risk Services API
  slug: validifi-riskservices-api
- baseURL: https://prod.ribbit.ai
  baseurl_source: declared
  description: The vConnect API from ValidiFI, for vconnect.
  name: ValidiFI V Connect API
  slug: validifi-vconnect-api
artifact_total: 25
common:
- group: agent
  href: https://artifacts.apis.io/validifi/agentic-access/validifi-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/validifi-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/validifi/rules/validifi-rules.yml
  title: ''
  type: Spectral
  url: rules/validifi-rules.yml
- group: design
  href: https://artifacts.apis.io/validifi/json-ld/validifi-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/validifi-context.jsonld
- group: design
  href: https://artifacts.apis.io/validifi/vocabulary/validifi-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/validifi-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/validifi/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/validifi/data-model/validifi-data-model.yml
  title: ''
  type: DataModel
  url: data-model/validifi-data-model.yml
- group: design
  href: https://artifacts.apis.io/validifi/components/validifi-components.yml
  title: ''
  type: Components
  url: components/validifi-components.yml
- group: design
  href: https://artifacts.apis.io/validifi/conventions/validifi-conventions.yml
  title: ''
  type: Conventions
  url: conventions/validifi-conventions.yml
- group: start
  href: https://artifacts.apis.io/validifi/sandbox/validifi-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/validifi-sandbox.yml
- group: operate
  href: https://artifacts.apis.io/validifi/lifecycle/validifi-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/validifi-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/validifi/lifecycle/validifi-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/validifi-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/validifi/errors/validifi-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/validifi-problem-types.yml
- group: design
  href: https://artifacts.apis.io/validifi/conformance/validifi-conformance.yml
  title: ''
  type: Conformance
  url: conformance/validifi-conformance.yml
- group: other
  href: https://artifacts.apis.io/validifi/overlays/validifi-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/validifi-openapi-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/validifi/llms/validifi-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/validifi-llms.txt
- group: agent
  href: https://artifacts.apis.io/validifi/well-known/validifi-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/validifi-well-known.yml
- group: other
  href: https://artifacts.apis.io/validifi/hosts/validifi-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/validifi-hosts.yml
- group: auth
  href: https://artifacts.apis.io/validifi/authentication/validifi-authentication.yml
  title: ''
  type: Authentication
  url: authentication/validifi-authentication.yml
- group: auth
  href: https://artifacts.apis.io/validifi/security/validifi-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/validifi-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/validifi/security/validifi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/validifi-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://validifi.com/
- group: operate
  title: ''
  type: Support
  url: https://validifi.com/support/
- group: operate
  title: ''
  type: Contact
  url: https://validifi.com/contact/
- group: company
  title: ''
  type: Blog
  url: https://validifi.com/category/blog/
- group: company
  title: ''
  type: AboutUs
  url: https://validifi.com/about-us/
- group: company
  title: ''
  type: Newsroom
  url: https://validifi.com/newsroom/
- group: auth
  title: ''
  type: Compliance
  url: https://validifi.com/compliance/
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.validifi.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://validifi.com/privacy-policy/
- group: company
  title: ''
  type: Partners
  url: https://validifi.com/partner-resources/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/validifi/
- group: other
  title: ''
  type: X
  url: http://www.x.com/validi_fi
created: '2026-12-24'
description: ValidiFI is a provider of alternative data and predictive analytics for bank account and payment intelligence. Financial institutions, fintechs, lenders and payment companies use its solutions (vIndex, vAccount, vFraud, vCredit, vAuth, vConnect and vInsightsync) to verify bank accounts, detect fraud, reduce ACH payment risk and improve lending and onboarding decisions using permissioned and non-permissioned data. Customers integrate through the ValidiFI v4 REST API (public reference at apidocs.ribbit.ai), batch, or the customer portal.
image: https://validifi.com/wp-content/uploads/2024/03/ValidiFI-logo-PMS_blue_green.svg
json_schemas:
- name: AffordAiReportRequest
  property_count: 3
  slug: validifi-afford-ai-report-request
- name: BankLinkAccountResult2
  property_count: 14
  slug: validifi-bank-link-account-result2
- name: CustomerResult
  property_count: 30
  slug: validifi-customer-result
- name: InsightsRequest
  property_count: 11
  slug: validifi-insights-request
- name: InsightsResult
  property_count: 6
  slug: validifi-insights-result
- name: ReportResponse
  property_count: 5
  slug: validifi-report-response
jsonld:
- class_count: 69
  name: Validifi Context
  property_count: 286
  slug: validifi-context
layout: provider
modified: '2026-12-24'
name: ValidiFI
nav: Providers
network: true
overview: 'ValidiFI publishes 3 API contracts, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including CONNECT API, Customer API, Getting Started API, and 4 more. Tagged areas include Company, Financial Services, Fintech, Bank Account Verification, and Fraud Prevention.


  The ValidiFI catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ValidiFI''s developer surface includes sandbox, authentication, support, engineering blog, and 28 more developer resources.'
plans:
- name: ValidiFI Plans Pricing
  plan_count: 0
  slug: validifi-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 0
  name: ValidiFI Rate Limits
  slug: validifi-rate-limits
rules:
- authorship: generated
  effective_rule_count: 104
  extends:
  - spectral:oas
  name: ValidiFI API Rules
  rule_count: 63
  severity_counts:
    error: 49
    hint: 0
    info: 6
    warn: 8
  slug: validifi-rules
score:
  band: developing
  composite: 42.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.08
      facet: regulatory
      mean: 19.5
      score: 20.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 42.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.09
  coverage:
    artifact_dirs: 28
    catalog_earned: 65.8
    catalog_earned_first_party: 0.0
    catalog_gap: 49.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 21.3
    contract_governance: 22.0
    contract_quality: 70.7
    developer_ergonomics: 45.9
    discoverability: 80.4
    operational_transparency: 7.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 20.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: ValidiFI Authentication
  slug: validifi-authentication
  summary_line: http · 2 schemes
- kind: domain-security
  name: ValidiFI Domain Security
  slug: validifi-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: ValidiFI Trust Center
  slug: validifi-trust-center
  summary_line: SOC 2
skill_count: 4
skills:
- name: validifi-create-and-list-customers
  slug: validifi-create-and-list-customers
  url: https://artifacts.apis.io/validifi/skills/validifi-create-and-list-customers.md
- name: validifi-manage-customers-accounts
  slug: validifi-manage-customers-accounts
  url: https://artifacts.apis.io/validifi/skills/validifi-manage-customers-accounts.md
- name: validifi-request-bankverify-plus
  slug: validifi-request-bankverify-plus
  url: https://artifacts.apis.io/validifi/skills/validifi-request-bankverify-plus.md
- name: validifi-run-insights-analysis
  slug: validifi-run-insights-analysis
  url: https://artifacts.apis.io/validifi/skills/validifi-run-insights-analysis.md
slug: validifi
tags:
- Company
- Financial Services
- Fintech
- Bank Account Verification
- Fraud Prevention
- Payments
- Alternative Data
- Risk Management
website: https://validifi.com/
---
