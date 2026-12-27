---
access_model:
  confidence: high
  label: Enterprise · Contact sales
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
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: false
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 44.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 7
  human_in_the_loop: 0
  name: Majesco Agentic Access
  operation_count: 12
  slug: majesco-agentic-access
  summary_line: 12 operations · 7 acting
api_count: 1
apis:
- baseURL: https://api.majesco.example.com
  baseurl_source: declared
  description: Premium billing and payment operations
  name: majesco Billing API
  slug: majesco-billing-api
- baseURL: https://api.majesco.example.com
  baseurl_source: declared
  description: Claims intake and management
  name: majesco Claims API
  slug: majesco-claims-api
- baseURL: https://api.majesco.example.com
  baseurl_source: declared
  description: Quote and bind operations for distribution channels
  name: majesco Distribution API
  slug: majesco-distribution-api
- baseURL: https://api.majesco.example.com
  baseurl_source: declared
  description: Insurance policy lifecycle management
  name: majesco Policies API
  slug: majesco-policies-api
artifact_total: 21
collections:
- collection_type: open
  name: Majesco Insurance Policy Administration Billing API
  slug: open-majesco-billing-api
- collection_type: open
  name: Majesco Insurance Policy Administration Billing Claims API
  slug: open-majesco-claims-api
- collection_type: open
  name: Majesco Insurance Policy Administration Billing Distribution API
  slug: open-majesco-distribution-api
- collection_type: open
  name: Majesco Insurance Policy Administration Billing Policies API
  slug: open-majesco-policies-api
- collection_type: open
  name: Majesco Insurance Policy Administration API
  slug: open-majesco-policy
common:
- group: other
  href: https://artifacts.apis.io/majesco/capabilities/majesco-capability-edges.yml
  title: Majesco Business Capability Map
  type: CapabilityMap
  url: capabilities/majesco-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/majesco/plans/majesco-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/majesco-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/majesco/rate-limits/majesco-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/majesco-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/majesco/finops/majesco-finops.yml
  title: ''
  type: FinOps
  url: finops/majesco-finops.yml
- group: agent
  href: https://artifacts.apis.io/majesco/agentic-access/majesco-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/majesco-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/majesco/security/majesco-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/majesco-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/majesco/security/majesco-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/majesco-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/majesco/authentication/majesco-authentication.yml
  title: ''
  type: Authentication
  url: authentication/majesco-authentication.yml
- group: auth
  href: https://artifacts.apis.io/majesco/scopes/majesco-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/majesco-scopes.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/majesco
- group: start
  title: ''
  type: Portal
  url: https://www.majesco.com/
- group: company
  title: ''
  type: Website
  url: https://www.majesco.com/
- group: docs
  title: ''
  type: JSONSchema
  url: https://raw.githubusercontent.com/api-evangelist/majesco/refs/heads/main/json-schema/majesco-policy-schema.json
- group: design
  title: ''
  type: JSONLDContext
  url: https://raw.githubusercontent.com/api-evangelist/majesco/refs/heads/main/json-ld/majesco-context.jsonld
- group: agent
  href: https://artifacts.apis.io/majesco/llms/majesco-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/majesco-llms.txt
- group: operate
  href: https://artifacts.apis.io/majesco/changelog/majesco-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/majesco-changelog.yml
- group: design
  href: https://artifacts.apis.io/majesco/lifecycle/majesco-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/majesco-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/majesco/conformance/majesco-conformance.yml
  title: ''
  type: Conformance
  url: conformance/majesco-conformance.yml
- group: auth
  href: https://artifacts.apis.io/majesco/security/majesco-trust-center.yml
  title: ''
  type: Compliance
  url: security/majesco-trust-center.yml
- group: design
  href: https://artifacts.apis.io/majesco/json-ld/majesco-ai-schema.jsonld
  title: schema.org SoftwareApplication (Majesco-published ai-schema.json)
  type: JSONLDContext
  url: json-ld/majesco-ai-schema.jsonld
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.majesco.com/privacy-policy/
- group: operate
  title: ''
  type: Support
  url: https://www.majesco.com/majesco-support/
- group: company
  title: ''
  type: Blog
  url: https://www.majesco.com/blog/
- group: other
  href: https://artifacts.apis.io/majesco/privacy/majesco-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/majesco-privacy-policy.yml
coverage:
  checked: '2026-09-17'
  detail: Majesco markets "thousands of APIs" through its APIM product but runs the gateway inside each carrier's own tenant, so there is no developer.majesco.com, api.majesco.com or docs.majesco.com (none of them resolve in DNS) and the API reference and release notes are delivered through the customer support portal at majescoprod.service-now.com/csm, which requires a signed-carrier login.
  evidence:
  - status: 200
    url: https://www.majesco.com/ecosystem-insurance-solutions/api-management/
  - status: 0
    url: https://developer.majesco.com/
  - status: 200
    url: https://support.majesco.com/
  - status: 200
    url: https://www.majesco.com/.well-known/api-catalog
  reason: customer-only-docs
  state: gated
created: '2026-05-04'
description: Majesco is a global provider of cloud-native insurance software for Property & Casualty and Life, Annuity & Health carriers, serving 130+ insurers worldwide from its Morristown, New Jersey headquarters. Founded in 1989, it unifies Policy, Billing and Claims administration on a single platform alongside digital engagement, distribution, analytics and risk & compliance products, with GenAI (Majesco Copilot) and agentic AI embedded across the core suites. Its ClaimVantage line covers L&H claims, disability and absence management. Majesco sells API Management (APIM) as a component of those suites rather than as a public developer program, so its API surface is provisioned per carrier tenant and is not publicly documented.
finops:
- has_sources: true
  method: derived
  name: Majesco Finops
  primary_unit: ''
  service_category: ''
  slug: majesco-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/majesco.png
json_schemas:
- name: Majesco Insurance Policy
  property_count: 14
  slug: majesco-policy
jsonld:
- class_count: 0
  name: Majesco Ai Schema Context
  property_count: 0
  slug: majesco-ai-schema
- class_count: 24
  name: Majesco Context
  property_count: 11
  slug: majesco-context
layout: provider
modified: '2026-09-17'
name: Majesco
nav: Providers
network: true
overview: 'Majesco publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Billing API, Claims API, Distribution API, and 1 more. Tagged areas include Insurance, Insurtech, Policy Administration, Claims, and Billing.


  The Majesco catalog on APIs.io includes 2 JSON-LD contexts and 1 Spectral governance ruleset.


  Majesco''s developer surface includes authentication, developer portal, changelog, support, engineering blog, and 19 more developer resources.'
plans:
- name: Majesco Plans Pricing
  plan_count: 0
  slug: majesco-plans-pricing
random_paper: 18
rate_limits:
- limit_count: 0
  name: Majesco Rate Limits
  slug: majesco-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Majesco — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 4
  slug: majesco-jsonschema-spectral-rules
scopes:
- name: Majesco Scopes
  scope_count: 2
  slug: majesco-scopes
  summary_line: 2 scopes · clientCredentials
score:
  band: developing
  composite: 43.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.72
      facet: regulatory
      mean: 16.6
      score: 34.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 41.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.84
  coverage:
    artifact_dirs: 30
    catalog_earned: 56.7
    catalog_earned_first_party: 0.0
    catalog_gap: 58.4
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 28.0
    contract_quality: 67.0
    developer_ergonomics: 37.2
    discoverability: 73.2
    operational_transparency: 14.3
  previous_composite: 43.8
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 4
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 2
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 34.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/majesco/majesco-2026-06-20T184906.png
security:
- kind: authentication
  name: Majesco Authentication
  slug: majesco-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: Majesco Domain Security
  slug: majesco-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Majesco Trust Center
  slug: majesco-trust-center
  summary_line: SOC 2, ISO 27001, HIPAA, GDPR
slug: majesco
tags:
- Insurance
- Insurtech
- Policy Administration
- Claims
- Billing
- Underwriting
- Life and Annuity
- Property and Casualty
- Absence Management
- Enterprise Software
- Invoicing
website: https://www.majesco.com/
---
