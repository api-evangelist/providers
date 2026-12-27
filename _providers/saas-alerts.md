---
access_model:
  confidence: medium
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
  - security
  trial: false
  try_now: true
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
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 28.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: SaaS Alerts Agentic Access
  operation_count: 5
  slug: saas-alerts-agentic-access
  summary_line: 5 operations
api_count: 1
apis:
- baseURL: https://api.saasalerts.com
  baseurl_source: declared
  description: SaaS security event queries and reporting
  name: SaaS Alerts Events API
  slug: saas-alerts-events-api
- baseURL: https://api.saasalerts.com
  baseurl_source: declared
  description: Security event report generation
  name: SaaS Alerts Reports API
  slug: saas-alerts-reports-api
artifact_total: 28
collections:
- collection_type: postman
  name: SaaS Alerts Events API
  slug: postman-saas-alerts-events-api
- collection_type: postman
  name: SaaS Alerts Events Reports API
  slug: postman-saas-alerts-reports-api
- collection_type: open
  name: SaaS Alerts Events API
  slug: open-saas-alerts-events-api
- collection_type: open
  name: SaaS Alerts Events Reports API
  slug: open-saas-alerts-reports-api
- collection_type: open
  name: SaaS Alerts API
  slug: open-saas-alerts
common:
- group: design
  href: https://artifacts.apis.io/saas-alerts/rules/saas-alerts-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/saas-alerts-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/saas-alerts/rules/saas-alerts-rules.yml
  title: ''
  type: Spectral
  url: rules/saas-alerts-rules.yml
- group: design
  href: https://artifacts.apis.io/saas-alerts/rules/saas-alerts-jsonschema-spectral-rules.yml
  title: ''
  type: Spectral
  url: rules/saas-alerts-jsonschema-spectral-rules.yml
- group: design
  href: https://artifacts.apis.io/saas-alerts/json-ld/saas-alerts-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/saas-alerts-context.jsonld
- group: design
  href: https://artifacts.apis.io/saas-alerts/vocabulary/saas-alerts-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/saas-alerts-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/saas-alerts/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/saas-alerts/data-model/saas-alerts-data-model.yml
  title: ''
  type: DataModel
  url: data-model/saas-alerts-data-model.yml
- group: design
  href: https://artifacts.apis.io/saas-alerts/errors/saas-alerts-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/saas-alerts-problem-types.yml
- group: design
  href: https://artifacts.apis.io/saas-alerts/conformance/saas-alerts-conformance.yml
  title: ''
  type: Conformance
  url: conformance/saas-alerts-conformance.yml
- group: other
  href: https://artifacts.apis.io/saas-alerts/hosts/saas-alerts-hosts.yml
  title: ''
  type: Hosts
  url: hosts/saas-alerts-hosts.yml
- group: other
  href: https://artifacts.apis.io/saas-alerts/vendors/saas-alerts-vendors.yml
  title: ''
  type: Vendors
  url: vendors/saas-alerts-vendors.yml
- group: commercial
  href: https://artifacts.apis.io/saas-alerts/plans/saas-alerts-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/saas-alerts-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/saas-alerts/rate-limits/saas-alerts-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/saas-alerts-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/saas-alerts/finops/saas-alerts-finops.yml
  title: ''
  type: FinOps
  url: finops/saas-alerts-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://saasalerts.com/blogs/
- group: company
  title: ''
  type: BlogRSS
  url: https://saasalerts.com/feed/
- group: other
  href: https://artifacts.apis.io/saas-alerts/capabilities/saas-alerts-capability-edges.yml
  title: SaaS Alerts Business Capability Map
  type: CapabilityMap
  url: capabilities/saas-alerts-capability-edges.yml
- group: other
  title: Kaseya
  type: ParentCompany
  url: https://apis.io/providers/kaseya/
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/saas-alerts/overview
- group: agent
  href: https://artifacts.apis.io/saas-alerts/agentic-access/saas-alerts-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/saas-alerts-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/saas-alerts/security/saas-alerts-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/saas-alerts-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/saas-alerts/authentication/saas-alerts-authentication.yml
  title: ''
  type: Authentication
  url: authentication/saas-alerts-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/saas-alerts
- group: company
  title: ''
  type: Website
  url: https://www.saasalerts.com
- group: docs
  title: ''
  type: Documentation
  url: https://help.saasalerts.kaseya.com/help/Content/Home/saas-alerts-msp-admin-guide.htm
- group: docs
  title: ''
  type: APIDocumentation
  url: https://help.saasalerts.kaseya.com/help/Content/How-To/using-the-saas-alerts-api.htm
- group: company
  title: ''
  type: Blog
  url: https://www.saasalerts.com/blog
- group: other
  title: ''
  type: PlatformOverview
  url: https://saasalerts.com/platform-overview-for-msps/
- group: build
  title: ''
  type: Integrations
  url: https://saasalerts.com/msp-tools/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.saasalerts.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.saasalerts.com/terms
- group: start
  title: ''
  type: Login
  url: https://app.saasalerts.com
- group: commercial
  title: ''
  type: Pricing
  url: https://www.saasalerts.com/pricing
- group: commercial
  href: https://artifacts.apis.io/saas-alerts/terms/saas-alerts-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/saas-alerts-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/saas-alerts/eligibility/saas-alerts-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/saas-alerts-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/saas-alerts/ai-preferences/saas-alerts-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/saas-alerts-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/saas-alerts/data-license/saas-alerts-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/saas-alerts-data-license.yml
coverage:
  checked: '2026-12-11'
  detail: Provider's documentation hosts only a Swagger UI for a LangGraph API unrelated to SaaS Alerts, with no owned OpenAPI spec.
  evidence:
  - status: 200
    url: https://ai-api.dev.saasalerts.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-03-27'
description: SaaS Alerts is a SaaS security monitoring platform purpose-built for Managed Service Providers (MSPs). The platform detects anomalous user behavior, data exfiltration, account compromise, and unauthorized access across cloud applications including Microsoft 365, Google Workspace, Salesforce, Slack, and Dropbox. Key capabilities include machine learning-based threat detection, automated remediation workflows, multi-tenant MSP management, and integration with PSA and RMM platforms. SaaS Alerts was acquired by Kaseya in 2023.
examples:
- key_count: 2
  name: SaaS Alerts List Security Events Example
  slug: saas-alerts-list-security-events-example
- key_count: 2
  name: SaaS Alerts Query Security Events Example
  slug: saas-alerts-query-security-events-example
finops:
- has_sources: false
  method: generated
  name: SaaS Alerts Finops
  primary_unit: request
  service_category: API
  slug: saas-alerts-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/saas-alerts.png
json_schemas:
- name: SaaS Alerts Security Alert
  property_count: 12
  slug: saas-alerts-alert
- name: AlertsResponse
  property_count: 2
  slug: saas-alerts-alerts-response
- name: CustomersResponse
  property_count: 2
  slug: saas-alerts-customers-response
- name: EventQueryRequest
  property_count: 9
  slug: saas-alerts-event-query-request
- name: EventsResponse
  property_count: 2
  slug: saas-alerts-events-response
- name: SaaS Alerts Security Event
  property_count: 11
  slug: saas-alerts-security-event
- name: UsersResponse
  property_count: 2
  slug: saas-alerts-users-response
json_structures:
- name: SaaS Alerts Security Event Structure
  property_count: 0
  slug: saas-alerts-security-event-structure
jsonld:
- class_count: 4
  name: Saas Alerts Context
  property_count: 12
  slug: saas-alerts-context
layout: provider
modified: '2026-10-06'
name: SaaS Alerts
nav: Providers
network: true
overview: 'SaaS Alerts publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Events API and Reports API. Tagged areas include MSP, SaaS Security, Security Monitoring, Threat Detection, and Microsoft 365.


  The SaaS Alerts catalog on APIs.io includes 1 JSON-LD context and 3 Spectral governance rulesets.


  SaaS Alerts'' developer surface includes engineering blog, authentication, documentation, pricing, and 33 more developer resources.'
plans:
- name: SaaS Alerts Plans Pricing
  plan_count: 3
  slug: saas-alerts-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 5
  name: SaaS Alerts Rate Limits
  slug: saas-alerts-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: SaaS Alerts — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: saas-alerts-jsonschema-spectral-rules
- authorship: generated
  effective_rule_count: 106
  extends:
  - spectral:oas
  name: SaaS Alerts API Rules
  rule_count: 65
  severity_counts:
    error: 63
    hint: 0
    info: 1
    warn: 1
  slug: saas-alerts-rules
- authorship: generated
  effective_rule_count: 58
  extends:
  - spectral:oas
  name: SaaS Alerts API Rules
  rule_count: 17
  severity_counts:
    error: 3
    hint: 0
    info: 1
    warn: 13
  slug: saas-alerts-spectral-rules
score:
  band: developing
  composite: 46.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.01
      facet: regulatory
      mean: 15.1
      score: 21.8
      weight: 0.15
    base: 45.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.51
  coverage:
    artifact_dirs: 41
    catalog_earned: 69.0
    catalog_earned_first_party: 0.0
    catalog_gap: 46.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 31.8
    contract_quality: 67.6
    developer_ergonomics: 33.1
    discoverability: 66.1
    operational_transparency: 7.1
  previous_composite: 46.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/saas-alerts/saas-alerts-2026-08-17T083027.png
security:
- kind: authentication
  name: SaaS Alerts Authentication
  slug: saas-alerts-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: SaaS Alerts Domain Security
  slug: saas-alerts-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
skill_count: 1
skills:
- name: saas-alerts-events-fetch
  slug: saas-alerts-events-fetch
  url: https://artifacts.apis.io/saas-alerts/skills/saas-alerts-events-fetch.md
slug: saas-alerts
tags:
- MSP
- SaaS Security
- Security Monitoring
- Threat Detection
- Microsoft 365
- Google Workspace
- MSSP
website: https://www.saasalerts.com
---
