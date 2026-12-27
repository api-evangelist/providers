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
  - security
  - sandbox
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
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 84
  human_in_the_loop: 1
  name: SmartHR Agentic Access
  operation_count: 141
  slug: smarthr-agentic-access
  summary_line: 141 operations · 84 acting · 1 human-in-the-loop
api_count: 2
apis:
- baseURL: https://{tenant}.smarthr.jp/api
  baseurl_source: declared
  description: Business establishments (jigyosho) registered for the tenant.
  name: SmartHR Business Establishments API
  slug: smarthr-business-establishments-api
- baseURL: https://{tenant}.smarthr.jp/api
  baseurl_source: declared
  description: Employee ("crew") records - the core personnel objects in SmartHR.
  name: SmartHR Crews API
  slug: smarthr-crews-api
- baseURL: https://{tenant}.smarthr.jp/api
  baseurl_source: declared
  description: Templates defining custom fields attached to crew records.
  name: SmartHR Custom Field Templates API
  slug: smarthr-custom-field-templates-api
- baseURL: https://{tenant}.smarthr.jp/api
  baseurl_source: declared
  description: Organizational departments that crews belong to.
  name: SmartHR Departments API
  slug: smarthr-departments-api
- baseURL: https://{tenant}.smarthr.jp/api
  baseurl_source: declared
  description: Employment type master data (full-time, part-time, contract, etc.).
  name: SmartHR Employment Types API
  slug: smarthr-employment-types-api
- baseURL: https://{tenant}.smarthr.jp/api
  baseurl_source: declared
  description: Webhook subscriptions that notify external systems of changes.
  name: SmartHR Webhooks API
  slug: smarthr-webhooks-api
- baseURL: https://{tenant}.smarthr.jp/api
  baseurl_source: declared
  description: カスタム家族項目テンプレートを操作します
  name: SmartHR カスタム家族項目テンプレート API
  slug: smarthr-default-api
artifact_total: 45
asyncapis:
- description: ''
  name: Kufu Smarthr Webhooks
  slug: kufu-smarthr-webhooks
collections:
- collection_type: open
  name: SmartHR Business Establishments API
  slug: open-smarthr-business-establishments-api
- collection_type: open
  name: SmartHR Business Establishments Crews API
  slug: open-smarthr-crews-api
- collection_type: open
  name: SmartHR Business Establishments Custom Field Templates API
  slug: open-smarthr-custom-field-templates-api
- collection_type: open
  name: SmartHR Business Establishments Departments API
  slug: open-smarthr-departments-api
- collection_type: open
  name: SmartHR Business Establishments Employment Types API
  slug: open-smarthr-employment-types-api
- collection_type: open
  name: SmartHR Business Establishments Webhooks API
  slug: open-smarthr-webhooks-api
- collection_type: open
  name: SmartHR API
  slug: open-smarthr
common:
- group: agent
  href: https://artifacts.apis.io/smarthr/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: start
  href: https://artifacts.apis.io/smarthr/sandbox/smarthr-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/smarthr-sandbox.yml
- group: operate
  href: https://artifacts.apis.io/smarthr/lifecycle/kufu-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/kufu-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/smarthr/rules/smarthr-rules.yml
  title: ''
  type: Spectral
  url: rules/smarthr-rules.yml
- group: design
  href: https://artifacts.apis.io/smarthr/json-ld/smarthr-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/smarthr-context.jsonld
- group: design
  href: https://artifacts.apis.io/smarthr/vocabulary/smarthr-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/smarthr-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/smarthr/data-model/smarthr-data-model.yml
  title: ''
  type: DataModel
  url: data-model/smarthr-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://smarthr.jp/about/security/
- group: design
  href: https://artifacts.apis.io/smarthr/errors/smarthr-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/smarthr-problem-types.yml
- group: design
  href: https://artifacts.apis.io/smarthr/conformance/smarthr-conformance.yml
  title: ''
  type: Conformance
  url: conformance/smarthr-conformance.yml
- group: other
  href: https://artifacts.apis.io/smarthr/overlays/smarthr-default-api-certification-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/smarthr-default-api-certification-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/smarthr/well-known/smarthr-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/smarthr-security.txt
- group: agent
  href: https://artifacts.apis.io/smarthr/well-known/smarthr-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/smarthr-well-known.yml
- group: other
  href: https://artifacts.apis.io/smarthr/hosts/smarthr-hosts.yml
  title: ''
  type: Hosts
  url: hosts/smarthr-hosts.yml
- group: build
  href: https://artifacts.apis.io/smarthr/integrations/smarthr-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/smarthr-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/smarthr/vendors/smarthr-vendors.yml
  title: ''
  type: Vendors
  url: vendors/smarthr-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://smarthr.jp/terms/
- group: operate
  title: ''
  type: Support
  url: https://support.smarthr.jp/ja/
- group: auth
  title: ''
  type: Security
  url: https://smarthr.jp/about/security/
- group: commercial
  title: ''
  type: Pricing
  url: https://smarthr.jp/pricing/
- group: start
  title: ''
  type: Login
  url: https://app.smarthr.jp/login
- group: auth
  href: https://artifacts.apis.io/smarthr/security/smarthr-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/smarthr-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/smarthr/security/smarthr-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/smarthr-vulnerability-disclosure.yml
- group: other
  href: https://artifacts.apis.io/smarthr/capabilities/smarthr-capability-edges.yml
  title: SmartHR Business Capability Map
  type: CapabilityMap
  url: capabilities/smarthr-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/smarthr/agentic-access/smarthr-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/smarthr-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/smarthr/security/smarthr-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/smarthr-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/smarthr/authentication/smarthr-authentication.yml
  title: ''
  type: Authentication
  url: authentication/smarthr-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/kufu
- group: company
  title: ''
  type: Website
  url: https://smarthr.jp/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.smarthr.jp/
- group: commercial
  href: https://artifacts.apis.io/smarthr/plans/smarthr-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/smarthr-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/smarthr/rate-limits/smarthr-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/smarthr-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/smarthr/finops/smarthr-finops.yml
  title: ''
  type: FinOps
  url: finops/smarthr-finops.yml
coverage:
  checked: '2026-12-11'
  detail: Developer portal pages return HTML shells with no accessible OpenAPI/AsyncAPI spec.
  evidence:
  - status: 404
    url: https://developer.smarthr.jp/openapi.json
  - status: 404
    url: https://developer.smarthr.jp/openapi.yaml
  reason: js-rendered-docs
  state: unreadable
created: '2026-07-12'
description: SmartHR is a leading Japanese cloud‑based Human Resources platform offering comprehensive SaaS solutions for employee management, payroll, labor compliance, and personnel data. Its multi‑tenant REST API allows secure access to crew (employee) records, department structures, employment types, business establishments, and customizable field templates, with webhook support for real‑time change notifications. Each tenant operates under its own subdomain (https://{tenant}.smarthr.jp/api) using Bearer token authentication, providing a robust, scalable foundation for modern HR operations across Japan.
finops:
- has_sources: true
  method: generated
  name: SmartHR Finops
  primary_unit: ''
  service_category: Human Resources and Personnel Management
  slug: smarthr-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/smarthr.png
json_schemas:
- name: BizEstablishment
  property_count: 7
  slug: smarthr-biz-establishment
- name: CrewCustomFieldTemplateInput
  property_count: 4
  slug: smarthr-crew-custom-field-template-input
- name: CrewCustomFieldTemplate
  property_count: 7
  slug: smarthr-crew-custom-field-template
- name: CrewInput
  property_count: 12
  slug: smarthr-crew-input
- name: Crew
  property_count: 16
  slug: smarthr-crew
- name: DepartmentInput
  property_count: 4
  slug: smarthr-department-input
- name: Department
  property_count: 7
  slug: smarthr-department
- name: Dependent
  property_count: 53
  slug: smarthr-dependent
- name: EmploymentTypeInput
  property_count: 1
  slug: smarthr-employment-type-input
- name: EmploymentType
  property_count: 5
  slug: smarthr-employment-type
- name: patchV1CrewsId
  property_count: 137
  slug: smarthr-patch-v1-crews-id
- name: postV1Crews
  property_count: 137
  slug: smarthr-post-v1-crews
- name: putV1CrewsId
  property_count: 137
  slug: smarthr-put-v1-crews-id
- name: TaxWithholdingSlip
  property_count: 113
  slug: smarthr-tax-withholding-slip
- name: WebhookInput
  property_count: 5
  slug: smarthr-webhook-input
- name: Webhook
  property_count: 8
  slug: smarthr-webhook
jsonld:
- class_count: 110
  name: Smarthr Context
  property_count: 490
  slug: smarthr-context
layout: provider
modified: '2026-07-12'
name: SmartHR
nav: Providers
network: true
overview: 'SmartHR publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Business Establishments API, Crews API, Custom Field Templates API, and 4 more. Tagged areas include Human Resources, HRIS, Labor Management, Payroll, and Japan.


  The SmartHR catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  SmartHR''s developer surface includes sandbox, support, pricing, authentication, documentation, and 28 more developer resources.'
plans:
- name: SmartHR Plans Pricing
  plan_count: 4
  slug: smarthr-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 4
  name: SmartHR Rate Limits
  slug: smarthr-rate-limits
rules:
- authorship: generated
  effective_rule_count: 109
  extends:
  - spectral:oas
  name: SmartHR API Rules
  rule_count: 68
  severity_counts:
    error: 57
    hint: 0
    info: 6
    warn: 5
  slug: smarthr-rules
score:
  band: strong
  composite: 60.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.15
      facet: regulatory
      mean: 18.8
      score: 39.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 57.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 60.0
  coverage:
    artifact_dirs: 38
    catalog_earned: 68.8
    catalog_earned_first_party: 0.0
    catalog_gap: 46.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 46.8
    contract_governance: 22.0
    contract_quality: 79.4
    developer_ergonomics: 54.1
    discoverability: 83.9
    operational_transparency: 50.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - japan
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - japan-korea
  previous_composite: 59.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: unknown
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 39.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/smarthr/smarthr-2026-09-02T155924.png
security:
- kind: authentication
  name: Kufu Authentication
  slug: kufu-authentication
  summary_line: 2 schemes
- kind: authentication
  name: SmartHR Authentication
  slug: smarthr-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: SmartHR Domain Security
  slug: smarthr-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: SmartHR Vulnerability Disclosure
  slug: smarthr-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: SmartHR Trust Center
  slug: smarthr-trust-center
  summary_line: SOC 2, ISO 27001
skill_count: 3
skills:
- name: smarthr-create-employment-type
  slug: smarthr-create-employment-type
  url: https://artifacts.apis.io/smarthr/skills/smarthr-create-employment-type.md
- name: smarthr-manage-crew-custom-field-templates
  slug: smarthr-manage-crew-custom-field-templates
  url: https://artifacts.apis.io/smarthr/skills/smarthr-manage-crew-custom-field-templates.md
- name: smarthr-webhook-management
  slug: smarthr-webhook-management
  url: https://artifacts.apis.io/smarthr/skills/smarthr-webhook-management.md
slug: smarthr
tags:
- Human Resources
- HRIS
- Labor Management
- Payroll
- Japan
- Employees
- Personnel
- Onboarding
- Software-as-a-Service
website: https://smarthr.jp/
---
