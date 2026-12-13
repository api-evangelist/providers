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
  dimensions:
    agent_card: false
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
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    pagination_ratio: paginated
    protected_resource_metadata: false
    rate_limit_signal: derived
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.6
  scored_at: '2026-12-12'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: Vistra Agentic Access
  operation_count: 5
  slug: vistra-agentic-access
  summary_line: 5 operations · 3 acting
api_count: 1
apis:
- baseURL: https://api.vistra.com
  baseurl_source: declared
  description: Document upload URL generation and completion notification
  name: Vistra Documents API
  slug: vistra-documents-api
- baseURL: https://api.vistra.com
  baseurl_source: declared
  description: Company incorporation request submission and management
  name: Vistra Incorporations API
  slug: vistra-incorporations-api
artifact_total: 20
collections:
- collection_type: open
  name: Vistra Incorporations Documents API
  slug: open-vistra-documents-api
- collection_type: open
  name: Vistra Documents Incorporations API
  slug: open-vistra-incorporations-api
- collection_type: open
  name: Vistra Incorporations API
  slug: open-vistra-incorporations
common:
- group: commercial
  href: https://artifacts.apis.io/vistra/plans/vistra-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/vistra-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/vistra/rate-limits/vistra-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/vistra-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/vistra/finops/vistra-finops.yml
  title: ''
  type: FinOps
  url: finops/vistra-finops.yml
- group: agent
  href: https://artifacts.apis.io/vistra/agentic-access/vistra-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/vistra-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/vistra/security/vistra-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/vistra-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/vistra/security/vistra-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/vistra-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/vistra/security/vistra-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vistra-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/vistra/authentication/vistra-authentication.yml
  title: ''
  type: Authentication
  url: authentication/vistra-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/vistra-energy
- group: company
  title: ''
  type: Website
  url: https://www.vistra.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://devportal.vistra.com/
- group: operate
  title: ''
  type: Help Center
  url: https://help.vistra.com/en/
- group: start
  title: ''
  type: Client Portals
  url: https://www.vistra.com/client-portals
- group: other
  title: ''
  type: Entity Management
  url: https://www.vistra.com/corporate/entity-management
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.vistra.com/privacy-policy
- group: docs
  href: https://artifacts.apis.io/vistra/openapi/_original/vistra-incorporations-openapi.yml
  title: ''
  type: OpenAPI
  url: openapi/_original/vistra-incorporations-openapi.yml
- group: docs
  href: https://artifacts.apis.io/vistra/json-schema/vistra-incorporation-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/vistra-incorporation-schema.json
- group: design
  href: https://artifacts.apis.io/vistra/json-ld/vistra-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/vistra-context.jsonld
- group: design
  href: https://artifacts.apis.io/vistra/vocabulary/vistra-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/vistra-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/vistra/rules/vistra-rules.yml
  title: ''
  type: SpectralRules
  url: rules/vistra-rules.yml
- group: company
  title: ''
  type: Blog
  url: https://vistra.com/insights/feed.xml
- group: other
  href: https://artifacts.apis.io/vistra/compliance/vistra-compliance.yml
  title: ''
  type: Attestations
  url: compliance/vistra-compliance.yml
created: '2026-03-21'
description: Vistra is a global corporate services provider operating in over 45 jurisdictions, offering entity management, incorporation, compliance, payroll, and fund administration services. The Vistra REST API enables developers to programmatically submit company incorporation requests in supported jurisdictions (initially British Virgin Islands), upload supporting documents to pre-signed storage URLs, and integrate Vistra's corporate services into business process workflows. Authentication uses OAuth2 bearer tokens obtained through the Vistra Developer Portal.
examples:
- key_count: 2
  name: Vistra Incorporations Createincorporation Example
  slug: vistra-incorporations-createIncorporation-example
- key_count: 2
  name: Vistra Incorporations Generatedocumentuploadurl Example
  slug: vistra-incorporations-generateDocumentUploadUrl-example
finops:
- has_sources: true
  method: generated
  name: Vistra Finops
  primary_unit: ''
  service_category: Energy / Electricity
  slug: vistra-finops
  template: false
image: https://www.vistra.com/themes/custom/vistra/logo.svg
json_schemas:
- name: Vistra Incorporation Request
  property_count: 8
  slug: vistra-incorporation
json_structures:
- name: Vistra Incorporation Structure
  property_count: 0
  slug: vistra-incorporation-structure
jsonld:
- class_count: 32
  name: Vistra Context
  property_count: 5
  slug: vistra-context
layout: provider
modified: '2026-05-19'
name: Vistra
nav: Providers
network: true
overview: 'Vistra publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Documents API and Incorporations API. Tagged areas include Compliance, Corporate Services, Entity Management, Finance, and Fortune 500.


  The Vistra catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Vistra''s developer surface includes authentication, engineering blog, and 20 more developer resources.'
plans:
- name: Vistra Plans Pricing
  plan_count: 1
  slug: vistra-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 1
  name: Vistra Rate Limits
  slug: vistra-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Vistra — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 2
    warn: 3
  slug: vistra-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 52
  extends:
  - spectral:oas
  name: Vistra API Rules
  rule_count: 11
  severity_counts:
    error: 3
    hint: 1
    info: 0
    warn: 7
  slug: vistra-rules
score:
  band: thin
  composite: 37.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.86
      facet: regulatory
      mean: 15.1
      score: 27.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 35.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.13
  coverage:
    artifact_dirs: 20
    catalog_earned: 58.0
    catalog_earned_first_party: 0.0
    catalog_gap: 57.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -0.2
  facets:
    access_clarity: 14.9
    contract_governance: 27.3
    contract_quality: 62.7
    developer_ergonomics: 27.9
    discoverability: 66.1
    operational_transparency: 14.3
  previous_composite: 37.3
  provenance:
    agentic_access: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 2
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.5
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/vistra/vistra-2026-06-20T201057.png
security:
- kind: authentication
  name: Vistra Authentication
  slug: vistra-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Vistra Domain Security
  slug: vistra-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Vistra Vulnerability Disclosure
  slug: vistra-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Vistra Trust Center
  slug: vistra-trust-center
  summary_line: ISO 27001, PCI DSS
slug: vistra
tags:
- Compliance
- Corporate Services
- Entity Management
- Finance
- Fortune 500
- Legal
website: https://www.vistra.com
---
