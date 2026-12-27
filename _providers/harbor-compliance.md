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
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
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
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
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
  score: 33.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 5
  human_in_the_loop: 0
  name: Harbor Compliance Agentic Access
  operation_count: 18
  slug: harbor-compliance-agentic-access
  summary_line: 18 operations · 5 acting
api_count: 1
apis:
- baseURL: https://api.harborcompliance.com/v1
  baseurl_source: spec
  description: Annual reports, compliance filings, and deadline tracking.
  name: Harbor Compliance Filings API
  slug: harbor-compliance-compliance-filings-api
- baseURL: https://api.harborcompliance.com/v1
  baseurl_source: spec
  description: Business entity management including corporations, LLCs, and other legal entities.
  name: Harbor Compliance Entities API
  slug: harbor-compliance-entities-api
- baseURL: https://api.harborcompliance.com/v1
  baseurl_source: spec
  description: State and jurisdiction information for compliance requirements.
  name: Harbor Compliance Jurisdictions API
  slug: harbor-compliance-jurisdictions-api
- baseURL: https://api.harborcompliance.com/v1
  baseurl_source: spec
  description: Business license applications, renewals, and status tracking across jurisdictions.
  name: Harbor Compliance Licenses API
  slug: harbor-compliance-licenses-api
- baseURL: https://api.harborcompliance.com/v1
  baseurl_source: spec
  description: Compliance service orders and fulfillment tracking.
  name: Harbor Compliance Orders API
  slug: harbor-compliance-orders-api
- baseURL: https://api.harborcompliance.com/v1
  baseurl_source: spec
  description: Registered agent appointment and management for business entities.
  name: Harbor Compliance Registered Agents API
  slug: harbor-compliance-registered-agents-api
artifact_total: 28
collections:
- collection_type: postman
  name: Harbor Compliance Compliance Filings API
  slug: postman-harbor-compliance-compliance-filings-api
- collection_type: postman
  name: Harbor Compliance Compliance Filings Entities API
  slug: postman-harbor-compliance-entities-api
- collection_type: postman
  name: Harbor Compliance Compliance Filings Jurisdictions API
  slug: postman-harbor-compliance-jurisdictions-api
- collection_type: postman
  name: Harbor Compliance Compliance Filings Licenses API
  slug: postman-harbor-compliance-licenses-api
- collection_type: postman
  name: Harbor Compliance Compliance Filings Orders API
  slug: postman-harbor-compliance-orders-api
- collection_type: postman
  name: Harbor Compliance Compliance Filings Registered Agents API
  slug: postman-harbor-compliance-registered-agents-api
- collection_type: open
  name: Harbor Compliance Compliance Filings API
  slug: open-harbor-compliance-compliance-filings-api
- collection_type: open
  name: Harbor Compliance Compliance Filings Entities API
  slug: open-harbor-compliance-entities-api
- collection_type: open
  name: Harbor Compliance Compliance Filings Jurisdictions API
  slug: open-harbor-compliance-jurisdictions-api
- collection_type: open
  name: Harbor Compliance Compliance Filings Licenses API
  slug: open-harbor-compliance-licenses-api
- collection_type: open
  name: Harbor Compliance Compliance Filings Orders API
  slug: open-harbor-compliance-orders-api
- collection_type: open
  name: Harbor Compliance Compliance Filings Registered Agents API
  slug: open-harbor-compliance-registered-agents-api
- collection_type: open
  name: Harbor Compliance API
  slug: open-harbor-compliance
common:
- group: commercial
  href: https://artifacts.apis.io/harbor-compliance/plans/harbor-compliance-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/harbor-compliance-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/harbor-compliance/rate-limits/harbor-compliance-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/harbor-compliance-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/harbor-compliance/finops/harbor-compliance-finops.yml
  title: ''
  type: FinOps
  url: finops/harbor-compliance-finops.yml
- group: other
  href: https://artifacts.apis.io/harbor-compliance/capabilities/harbor-compliance-capability-edges.yml
  title: Harbor Compliance Business Capability Map
  type: CapabilityMap
  url: capabilities/harbor-compliance-capability-edges.yml
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://www.postman.com/kinlaneapi/harbor-compliance/overview
- group: agent
  href: https://artifacts.apis.io/harbor-compliance/agentic-access/harbor-compliance-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/harbor-compliance-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/harbor-compliance/security/harbor-compliance-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/harbor-compliance-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/harbor-compliance/authentication/harbor-compliance-authentication.yml
  title: ''
  type: Authentication
  url: authentication/harbor-compliance-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/harbor-compliance
- group: start
  title: ''
  type: Portal
  url: https://developers.harborcompliance.com/
- group: company
  title: ''
  type: Website
  url: https://www.harborcompliance.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developers.harborcompliance.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://help.harborcompliance.com/getting-started
- group: company
  title: ''
  type: Blog
  url: https://www.harborcompliance.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://www.harborcompliance.com/contact
- group: start
  title: ''
  type: Login
  url: https://www.harborcompliance.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.harborcompliance.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.harborcompliance.com/privacy-policy
- group: auth
  title: ''
  type: Security
  url: https://www.harborcompliance.com/security
- group: design
  href: https://artifacts.apis.io/harbor-compliance/json-ld/harbor-compliance-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/harbor-compliance-context.jsonld
- group: docs
  href: https://artifacts.apis.io/harbor-compliance/json-schema/harbor-compliance-entity-schema.json
  title: ''
  type: JSONSchema
  url: json-schema/harbor-compliance-entity-schema.json
- group: other
  href: https://artifacts.apis.io/harbor-compliance/privacy/harbor-compliance-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/harbor-compliance-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/harbor-compliance/compliance/harbor-compliance-compliance.yml
  title: ''
  type: Attestations
  url: compliance/harbor-compliance-compliance.yml
created: '2025-02-17'
description: Harbor Compliance is a compliance management platform that helps businesses streamline compliance workflows, save staff hours, and enhance client relationships. The platform provides tools for managing business licensing, registered agent services, and compliance tracking.
finops:
- has_sources: false
  method: generated
  name: Harbor Compliance Finops
  primary_unit: request
  service_category: API
  slug: harbor-compliance-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/harbor-compliance.png
json_schemas:
- name: Harbor Compliance Business Entity
  property_count: 12
  slug: harbor-compliance-entity
jsonld:
- class_count: 0
  name: Harbor Compliance Context
  property_count: 5
  slug: harbor-compliance-context
layout: provider
modified: '2026-09-16'
name: Harbor Compliance
nav: Providers
network: true
overview: 'Harbor Compliance publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Filings API, Entities API, Jurisdictions API, and 3 more. Tagged areas include Business Licensing, Compliance, Legal, and Regulatory.


  The Harbor Compliance catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Harbor Compliance''s developer surface includes authentication, developer portal, documentation, getting-started guide, engineering blog, support, and 17 more developer resources.'
plans:
- name: Harbor Compliance Plans Pricing
  plan_count: 3
  slug: harbor-compliance-plans-pricing
random_paper: 14
rate_limits:
- limit_count: 5
  name: Harbor Compliance Rate Limits
  slug: harbor-compliance-rate-limits
rules:
- authorship: generated
  effective_rule_count: 6
  extends: []
  name: Harbor Compliance — jsonschema rules
  rule_count: 6
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 5
  slug: harbor-compliance-jsonschema-spectral-rules
score:
  band: developing
  composite: 42.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.38
      facet: regulatory
      mean: 15.1
      score: 24.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 42.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.9
  coverage:
    artifact_dirs: 23
    catalog_earned: 46.7
    catalog_earned_first_party: 0.0
    catalog_gap: 68.4
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 9.8
    contract_quality: 66.7
    developer_ergonomics: 40.7
    discoverability: 55.4
    operational_transparency: 16.7
  previous_composite: 42.9
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/harbor-compliance/harbor-compliance-2026-06-20T182514.png
security:
- kind: authentication
  name: Harbor Compliance Authentication
  slug: harbor-compliance-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Harbor Compliance Domain Security
  slug: harbor-compliance-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: harbor-compliance
tags:
- Business Licensing
- Compliance
- Legal
- Regulatory
website: https://www.harborcompliance.com/
---
