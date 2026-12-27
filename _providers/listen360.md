---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    auth_clarity: false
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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.5
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: The Listen360 REST API provides programmatic access to organizations, customers, jobs, memberships, technicians, custom attributes, reviews, and file uploads.
  name: Listen360 REST API
  slug: listen360-rest-api
- baseURL: https://app.listen360.com
  baseurl_source: declared
  description: 'Listen360 API as documented publicly: 9 operations. Contract generated from the documentation by API Evangelist (2026-11-16); not the provider''s own document.'
  name: Listen360 API
  slug: listen360-api
artifact_total: 9
common:
- group: other
  href: https://artifacts.apis.io/listen360/capabilities/listen360-capability-edges.yml
  title: Listen360 Business Capability Map
  type: CapabilityMap
  url: capabilities/listen360-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/listen360/rules/listen360-rules.yml
  title: ''
  type: Spectral
  url: rules/listen360-rules.yml
- group: design
  href: https://artifacts.apis.io/listen360/json-ld/listen360-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/listen360-context.jsonld
- group: design
  href: https://artifacts.apis.io/listen360/vocabulary/listen360-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/listen360-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/listen360/data-model/listen360-data-model.yml
  title: ''
  type: DataModel
  url: data-model/listen360-data-model.yml
- group: design
  href: https://artifacts.apis.io/listen360/conformance/listen360-conformance.yml
  title: ''
  type: Conformance
  url: conformance/listen360-conformance.yml
- group: other
  href: https://artifacts.apis.io/listen360/hosts/listen360-hosts.yml
  title: ''
  type: Hosts
  url: hosts/listen360-hosts.yml
- group: other
  href: https://artifacts.apis.io/listen360/vendors/listen360-vendors.yml
  title: ''
  type: Vendors
  url: vendors/listen360-vendors.yml
- group: other
  title: ''
  type: Leadership
  url: https://www.listen360.com/leadership/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developers.listen360.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/listen360
- group: auth
  href: https://artifacts.apis.io/listen360/security/listen360-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/listen360-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.listen360.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.listen360.com/platform
- group: operate
  title: ''
  type: Support
  url: https://www.listen360.com/support
- group: company
  title: ''
  type: Blog
  url: https://www.listen360.com/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.listen360.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.listen360.com/terms-of-service
coverage:
  checked: '2026-11-16'
  detail: The provider's documentation is HTML pages without a published OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contract.
  evidence:
  - status: 200
    url: https://developers.listen360.com/rest-api-overview.html
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-16'
description: Listen360 provides a customer experience management platform for enterprise multi-location brands, franchises, and private equity‑backed businesses. It transforms customer feedback into actionable intelligence, helping companies improve consistency, strengthen reputation, reduce revenue leakage, and drive predictable growth across all locations. The platform offers survey collection, NPS and satisfaction measurement, AI‑powered analytics, and reporting tools to turn insights into strategic actions.
json_schemas:
- name: GetOrganizations1ReviewsCsvResponse
  property_count: 1
  slug: listen360-get-organizations1-reviews-csv-response
- name: PostOrganizationsXmlRequest
  property_count: 24
  slug: listen360-post-organizations-xml-request
- name: PostOrganizationsXmlResponse
  property_count: 37
  slug: listen360-post-organizations-xml-response
- name: PostUploadRequest
  property_count: 1
  slug: listen360-post-upload-request
jsonld:
- class_count: 4
  name: Listen360 Context
  property_count: 38
  slug: listen360-context
layout: provider
modified: '2026-11-16'
name: Listen360
nav: Providers
network: true
overview: 'Listen360 is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Customer Experience, Feedback Management, Reputation Management, Enterprise Software, and Multi-Location Brands.


  The Listen360 catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Listen360''s developer surface includes documentation, support, engineering blog, and 15 more developer resources.'
random_paper: 8
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: Listen360 API Rules
  rule_count: 41
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 1
  slug: listen360-rules
score:
  band: emerging
  composite: 23.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    base: 23.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.4
  coverage:
    artifact_dirs: 19
    catalog_earned: 52.8
    catalog_earned_first_party: 0.0
    catalog_gap: 62.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 22.0
    contract_quality: 24.8
    developer_ergonomics: 25.6
    discoverability: 55.4
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 23.4
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/listen360/listen360-2026-12-08T224916.png
security:
- kind: domain-security
  name: Listen360 Domain Security
  slug: listen360-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: listen360
tags:
- Customer Experience
- Feedback Management
- Reputation Management
- Enterprise Software
- Multi-Location Brands
- NPS
- Survey Platform
website: https://www.listen360.com/
---
