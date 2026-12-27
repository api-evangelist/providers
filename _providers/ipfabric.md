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
api_count: 2
apis:
- description: API documentation for IP Fabric platform
  name: IP Fabric API
  slug: ip-fabric-api
- baseURL: https://demo3.ipfabric.io
  baseurl_source: declared
  description: IP Fabric API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-04); not the provider's own document.
  name: IP Fabric API
  slug: ipfabric-api
artifact_total: 13
common:
- group: other
  href: https://artifacts.apis.io/ipfabric/capabilities/ipfabric-capability-edges.yml
  title: IP Fabric Business Capability Map
  type: CapabilityMap
  url: capabilities/ipfabric-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/ipfabric/rules/ipfabric-rules.yml
  title: ''
  type: Spectral
  url: rules/ipfabric-rules.yml
- group: design
  href: https://artifacts.apis.io/ipfabric/json-ld/ipfabric-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/ipfabric-context.jsonld
- group: design
  href: https://artifacts.apis.io/ipfabric/vocabulary/ipfabric-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/ipfabric-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/ipfabric/data-model/ipfabric-data-model.yml
  title: ''
  type: DataModel
  url: data-model/ipfabric-data-model.yml
- group: operate
  href: https://artifacts.apis.io/ipfabric/changelog/ipfabric-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/ipfabric-changelog.yml
- group: auth
  title: ''
  type: Compliance
  url: https://ipfabric.io/
- group: design
  href: https://artifacts.apis.io/ipfabric/lifecycle/ipfabric-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/ipfabric-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/ipfabric/conformance/ipfabric-conformance.yml
  title: ''
  type: Conformance
  url: conformance/ipfabric-conformance.yml
- group: agent
  href: https://artifacts.apis.io/ipfabric/llms/ipfabric-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ipfabric-llms.txt
- group: other
  href: https://artifacts.apis.io/ipfabric/hosts/ipfabric-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ipfabric-hosts.yml
- group: other
  href: https://artifacts.apis.io/ipfabric/vendors/ipfabric-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ipfabric-vendors.yml
- group: build
  href: https://artifacts.apis.io/ipfabric/packages/ipfabric-packages.yml
  title: ''
  type: SDKs
  url: packages/ipfabric-packages.yml
- group: build
  href: https://artifacts.apis.io/ipfabric/packages/ipfabric-packages.yml
  title: ''
  type: Packages
  url: packages/ipfabric-packages.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://ipfabric.io/privacy-policy/
- group: commercial
  title: ''
  type: Pricing
  url: https://ipfabric.io/pricing/
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.ipfabric.io/releases/
- group: company
  title: ''
  type: Blog
  url: https://ipfabric.io/blog/
- group: auth
  href: https://artifacts.apis.io/ipfabric/security/ipfabric-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/ipfabric-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/ipfabric/security/ipfabric-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ipfabric-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://ipfabric.io
- group: docs
  title: ''
  type: Documentation
  url: https://docs.ipfabric.io/latest/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.ipfabric.io/latest/IP_Fabric_API/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://partner.ipfabric.io
coverage:
  checked: '2026-12-04'
  detail: Documentation portal renders HTML and does not expose a machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://docs.ipfabric.io/latest/IP_Fabric_API/
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-04'
description: IP Fabric provides a network assurance platform that delivers comprehensive visibility, validation, and intelligence for enterprise networks. Founded on the principle that digital services rely on stable, secure, and agile network infrastructure, IP Fabric helps organizations achieve network assurance, compliance, and operational excellence through its digital twin technology.
image: https://ipfabric.io/wp-content/uploads/2026/09/1200-x-630-WordPress-Feature-Image-1.png
json_schemas:
- name: PostApiTablesInventoryApplicationsResponse
  property_count: 2
  slug: ipfabric-post-api-tables-inventory-applications-response
- name: PostApiTablesLabelsRequest
  property_count: 4
  slug: ipfabric-post-api-tables-labels-request
- name: PostLabelsAssignmentsRequest
  property_count: 5
  slug: ipfabric-post-labels-assignments-request
- name: PostLabelsAssignmentsUnassignRequest
  property_count: 4
  slug: ipfabric-post-labels-assignments-unassign-request
- name: PostLabelsResponse
  property_count: 7
  slug: ipfabric-post-labels-response
- name: PostTablesLabelsRequest
  property_count: 4
  slug: ipfabric-post-tables-labels-request
jsonld:
- class_count: 26
  name: Ipfabric Context
  property_count: 37
  slug: ipfabric-context
layout: provider
modified: '2026-12-04'
name: IP Fabric
nav: Providers
network: true
overview: 'IP Fabric is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Networks, Automation, Digital Twin, and Enterprise.


  The IP Fabric catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  IP Fabric''s developer surface includes changelog, pricing, engineering blog, documentation, API reference, and 19 more developer resources.'
random_paper: 32
rate_limits:
- limit_count: 0
  name: IP Fabric Rate Limits
  slug: ipfabric-rate-limits
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: IP Fabric API Rules
  rule_count: 45
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 5
  slug: ipfabric-rules
score:
  band: thin
  composite: 29.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    base: 29.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.88
  coverage:
    artifact_dirs: 24
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 22.0
    contract_quality: 30.1
    developer_ergonomics: 25.6
    discoverability: 64.3
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 29.9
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
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ipfabric/ipfabric-2026-12-08T221217.png
security:
- kind: domain-security
  name: IP Fabric Domain Security
  slug: ipfabric-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: IP Fabric Trust Center
  slug: ipfabric-trust-center
  summary_line: SOC 2, ISO 27001, PCI DSS, HIPAA
slug: ipfabric
tags:
- Company
- Networks
- Automation
- Digital Twin
- Enterprise
website: https://ipfabric.io
---
