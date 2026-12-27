---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Enterprise · Self-serve signup
  onboarding: self-serve
  pricing: enterprise
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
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
    pagination_ratio: na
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
  score: 15.4
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Labcorp supports HL7 FHIR-based exchange of laboratory orders, results, and diagnostic reports with provider and health-system EHR systems. The interface typically exposes FHIR resources such as Servi
  name: Labcorp FHIR API
  slug: labcorp-fhir-api
- baseURL: https://orders.services.sandbox.aperture.labcorp.com
  baseurl_source: declared
  description: Labcorp API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-10); not the provider's own document.
  name: Labcorp API
  slug: labcorp-api
artifact_total: 10
common:
- group: design
  href: https://artifacts.apis.io/labcorp/rules/labcorp-rules.yml
  title: ''
  type: Spectral
  url: rules/labcorp-rules.yml
- group: design
  href: https://artifacts.apis.io/labcorp/json-ld/labcorp-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/labcorp-context.jsonld
- group: design
  href: https://artifacts.apis.io/labcorp/vocabulary/labcorp-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/labcorp-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/labcorp/data-model/labcorp-data-model.yml
  title: ''
  type: DataModel
  url: data-model/labcorp-data-model.yml
- group: auth
  href: https://artifacts.apis.io/labcorp/authentication/labcorp-authentication.yml
  title: ''
  type: Authentication
  url: authentication/labcorp-authentication.yml
- group: design
  href: https://artifacts.apis.io/labcorp/conformance/labcorp-conformance.yml
  title: ''
  type: Conformance
  url: conformance/labcorp-conformance.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://developer.labcorp.com/getting-started
- group: agent
  href: https://artifacts.apis.io/labcorp/llms/labcorp-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/labcorp-llms.txt
- group: other
  href: https://artifacts.apis.io/labcorp/hosts/labcorp-hosts.yml
  title: ''
  type: Hosts
  url: hosts/labcorp-hosts.yml
- group: build
  href: https://artifacts.apis.io/labcorp/integrations/labcorp-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/labcorp-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/labcorp/vendors/labcorp-vendors.yml
  title: ''
  type: Vendors
  url: vendors/labcorp-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.labcorp.com/compliance/privacy/web/terms-conditions
- group: company
  title: ''
  type: Newsroom
  url: https://www.labcorp.com/newsroom
- group: start
  title: ''
  type: Login
  url: https://dashboard.labcorp.com/labcorp/login
- group: other
  title: ''
  type: Leadership
  url: https://www.labcorp.com/about/our-story/leadership
- group: docs
  title: ''
  type: Documentation
  url: https://developer.labcorp.com/
- group: commercial
  href: https://artifacts.apis.io/labcorp/plans/labcorp-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/labcorp-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/labcorp/rate-limits/labcorp-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/labcorp-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/labcorp/finops/labcorp-finops.yml
  title: ''
  type: FinOps
  url: finops/labcorp-finops.yml
- group: auth
  href: https://artifacts.apis.io/labcorp/security/labcorp-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/labcorp-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/labcorp-clinical-development
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/labcorp
- group: company
  title: ''
  type: Website
  url: https://www.labcorp.com
- group: operate
  title: ''
  type: Support
  url: https://www.labcorp.com/help
- group: company
  title: ''
  type: Blog
  url: https://www.labcorp.com/about/news
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.labcorp.com/hipaa-privacy
- group: company
  title: ''
  type: Investor Relations
  url: https://ir.labcorp.com/
- group: operate
  title: ''
  type: Contact
  url: https://www.labcorp.com/labcorp-link
coverage:
  checked: '2026-12-09'
  detail: Developer portal pages are JavaScript-rendered and provide no machine‑readable OpenAPI or other contract.
  evidence:
  - status: 200
    url: https://developer.labcorp.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-03-21'
description: Labcorp is a leading global life sciences company that provides comprehensive diagnostic testing, drug development services, and health information solutions. It enables patients, clinicians, and biopharma partners to make informed healthcare decisions by delivering accurate, timely laboratory results and advanced analytics. While Labcorp supports HL7/FHIR‑based integration for laboratory orders and results exchange with electronic health record (EHR) systems, it does not maintain a publicly accessible developer portal. Access to its APIs is typically granted through formal integration agreements with health‑systems and biopharma organizations, ensuring secure and compliant data exchange.
finops:
- has_sources: true
  method: generated
  name: Labcorp Finops
  primary_unit: ''
  service_category: Healthcare / Diagnostics
  slug: labcorp-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/labcorp.png
json_schemas:
- name: PostCheckabnbytestcodesRequest
  property_count: 6
  slug: labcorp-post-checkabnbytestcodes-request
jsonld:
- class_count: 1
  name: Labcorp Context
  property_count: 6
  slug: labcorp-context
layout: provider
modified: '2026-07-25'
name: Labcorp
nav: Providers
network: true
overview: 'Labcorp is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Diagnostics, FHIR, Fortune 500, Healthcare, and Laboratory.


  The Labcorp catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Labcorp''s developer surface includes authentication, getting-started guide, documentation, support, engineering blog, and 23 more developer resources.'
plans:
- name: Labcorp Plans Pricing
  plan_count: 2
  slug: labcorp-plans-pricing
random_paper: 19
rate_limits:
- limit_count: 2
  name: Labcorp Rate Limits
  slug: labcorp-rate-limits
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: Labcorp API Rules
  rule_count: 44
  severity_counts:
    error: 41
    hint: 0
    info: 2
    warn: 1
  slug: labcorp-rules
score:
  band: thin
  composite: 30.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.59
      facet: regulatory
      mean: 12.1
      score: 16.0
      weight: 0.15
    base: 30.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.83
  coverage:
    artifact_dirs: 25
    catalog_earned: 52.2
    catalog_earned_first_party: 0.0
    catalog_gap: 62.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 22.0
    contract_quality: 21.2
    developer_ergonomics: 39.5
    discoverability: 67.9
    operational_transparency: 9.5
  previous_composite: 30.8
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 16.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/labcorp/labcorp-2026-06-20T184236.png
security:
- kind: authentication
  name: Labcorp Authentication
  slug: labcorp-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Labcorp Domain Security
  slug: labcorp-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: labcorp
tags:
- Diagnostics
- FHIR
- Fortune 500
- Healthcare
- Laboratory
- Life Sciences
- Genomics
- Oncology
- Precision Medicine
website: https://www.labcorp.com
---
