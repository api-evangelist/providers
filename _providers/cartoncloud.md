---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - rate-limits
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
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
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
  score: 15.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.cartoncloud.com
  baseurl_source: declared
  description: 'CartonCloud API as documented publicly: 22 operations. Contract generated from the documentation by API Evangelist (2026-11-15); not the provider''s own document.'
  name: CartonCloud API
  slug: cartoncloud-api
artifact_total: 12
common:
- group: other
  href: https://artifacts.apis.io/cartoncloud/capabilities/cartoncloud-capability-edges.yml
  title: CartonCloud Business Capability Map
  type: CapabilityMap
  url: capabilities/cartoncloud-capability-edges.yml
- group: operate
  href: https://artifacts.apis.io/cartoncloud/rate-limits/cartoncloud-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/cartoncloud-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/cartoncloud/rules/cartoncloud-rules.yml
  title: ''
  type: Spectral
  url: rules/cartoncloud-rules.yml
- group: design
  href: https://artifacts.apis.io/cartoncloud/json-ld/cartoncloud-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/cartoncloud-context.jsonld
- group: design
  href: https://artifacts.apis.io/cartoncloud/vocabulary/cartoncloud-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/cartoncloud-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/cartoncloud/data-model/cartoncloud-data-model.yml
  title: ''
  type: DataModel
  url: data-model/cartoncloud-data-model.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.cartoncloud.com/
- group: design
  href: https://artifacts.apis.io/cartoncloud/conformance/cartoncloud-conformance.yml
  title: ''
  type: Conformance
  url: conformance/cartoncloud-conformance.yml
- group: agent
  href: https://artifacts.apis.io/cartoncloud/llms/cartoncloud-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/cartoncloud-llms.txt
- group: auth
  href: https://artifacts.apis.io/cartoncloud/well-known/cartoncloud-careers-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/cartoncloud-careers-security.txt
- group: agent
  href: https://artifacts.apis.io/cartoncloud/well-known/cartoncloud-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/cartoncloud-well-known.yml
- group: other
  href: https://artifacts.apis.io/cartoncloud/hosts/cartoncloud-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cartoncloud-hosts.yml
- group: other
  href: https://artifacts.apis.io/cartoncloud/vendors/cartoncloud-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cartoncloud-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://app.cartoncloud.com/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://help.cartoncloud.com/knowledge
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://app.cartoncloud.com/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://www.cartoncloud.com/resource-categories/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://help.cartoncloud.com/knowledge/dock-management-admin-setup
- group: docs
  title: ''
  type: Documentation
  url: https://api-docs.cartoncloud.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/cartoncloud
- group: auth
  href: https://artifacts.apis.io/cartoncloud/security/cartoncloud-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/cartoncloud-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/cartoncloud/security/cartoncloud-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cartoncloud-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cartoncloud.com/
created: '2026-11-15'
description: CartonCloud provides purpose‑built logistics software for 3PLs, in‑house logistics teams and transport companies. Founded in 2012 in Australia, the platform combines warehouse management, inventory control, mobile barcode scanning, route optimisation, electronic proof of delivery and real‑time notifications into a single cloud‑based solution. Over 600 logistics teams worldwide use CartonCloud to streamline operations, reduce manual data entry and improve visibility across warehousing and transport.
image: https://cdn.prod.website-files.com/694e926bc2ae03e8459baad7/6a2f85a3172fd222e55a3034_OG%20image%20tag%20-%20website.png
json_schemas:
- name: GetTenantsTenantidConsignmentsConsignmentidResponse
  property_count: 19
  slug: cartoncloud-get-tenants-tenantid-consignments-consignmentid-response
- name: PatchTenantsTenantidConsignmentsConsignmentidRequest
  property_count: 11
  slug: cartoncloud-patch-tenants-tenantid-consignments-consignmentid-request
- name: PatchTenantsTenantidConsignmentsConsignmentidResponse
  property_count: 19
  slug: cartoncloud-patch-tenants-tenantid-consignments-consignmentid-response
- name: PostTenantsTenantidConsignmentsDownloadLabelsRequest
  property_count: 2
  slug: cartoncloud-post-tenants-tenantid-consignments-download-labels-request
- name: PostTenantsTenantidConsignmentsQuoteRequest
  property_count: 12
  slug: cartoncloud-post-tenants-tenantid-consignments-quote-request
- name: PutTenantsTenantidConsignmentsConsignmentidItemsIdRequest
  property_count: 7
  slug: cartoncloud-put-tenants-tenantid-consignments-consignmentid-items-id-request
jsonld:
- class_count: 32
  name: Cartoncloud Context
  property_count: 42
  slug: cartoncloud-context
layout: provider
modified: '2026-11-15'
name: CartonCloud
nav: Providers
network: true
overview: 'CartonCloud is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Logistics, Software, Warehouse Management, Transportation, and Cloud.


  The CartonCloud catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  CartonCloud''s developer surface includes support, engineering blog, getting-started guide, documentation, and 19 more developer resources.'
random_paper: 22
rate_limits:
- limit_count: 1
  name: CartonCloud Rate Limits
  slug: cartoncloud-rate-limits
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: CartonCloud API Rules
  rule_count: 49
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 3
  slug: cartoncloud-rules
score:
  band: thin
  composite: 35.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.39
      facet: regulatory
      mean: 15.1
      score: 24.4
      weight: 0.15
    base: 34.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.82
  coverage:
    artifact_dirs: 18
    catalog_earned: 70.8
    catalog_earned_first_party: 8.0
    catalog_gap: 44.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 22.0
    contract_quality: 30.1
    developer_ergonomics: 27.9
    discoverability: 83.9
    operational_transparency: 33.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 35.8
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
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: CartonCloud Domain Security
  slug: cartoncloud-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: CartonCloud Trust Center
  slug: cartoncloud-trust-center
  summary_line: SOC 2, ISO 27001
slug: cartoncloud
tags:
- Logistics
- Software
- Warehouse Management
- Transportation
- Cloud
website: https://cartoncloud.com/
---
