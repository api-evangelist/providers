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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 17.7
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API documentation for Heroic's dark web monitoring and breach detection services.
  name: Heroic API
  slug: heroic-com-api-2
- baseURL: https://api.heroic.com
  baseurl_source: declared
  description: Heroic API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-30); not the provider's own document.
  name: Heroic API
  slug: heroic-com-api
artifact_total: 10
common:
- group: company
  title: ''
  type: Website
  url: https://heroic.com
- group: other
  href: https://artifacts.apis.io/heroic-com/capabilities/heroic-com-capability-edges.yml
  title: Heroic Business Capability Map
  type: CapabilityMap
  url: capabilities/heroic-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/heroic-com/well-known/heroic-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/heroic-com-well-known.yml
- group: design
  href: https://artifacts.apis.io/heroic-com/rules/heroic-com-rules.yml
  title: ''
  type: Spectral
  url: rules/heroic-com-rules.yml
- group: design
  href: https://artifacts.apis.io/heroic-com/json-ld/heroic-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/heroic-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/heroic-com/vocabulary/heroic-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/heroic-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/heroic-com/data-model/heroic-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/heroic-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/heroic-com/conformance/heroic-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/heroic-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/heroic-com/hosts/heroic-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/heroic-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/heroic-com/vendors/heroic-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/heroic-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/heroic-com/security/heroic-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/heroic-com-domain-security.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://heroic.com/api-documentation/
- group: docs
  title: ''
  type: Documentation
  url: https://heroic.com/api-documentation/
- group: docs
  title: ''
  type: APIReference
  url: https://heroic.com/api-documentation/
- group: start
  title: ''
  type: GettingStarted
  url: https://heroic.com/api-documentation/
- group: operate
  title: ''
  type: Support
  url: https://heroic.com/company/contact-us/
- group: company
  title: ''
  type: Blog
  url: https://heroic.com/resources/blog/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://heroic.com/legal/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://heroic.com/legal/terms-of-service
coverage:
  checked: '2026-11-30'
  detail: API documentation page is a JavaScript‑rendered WordPress site, no machine‑readable OpenAPI spec was found.
  evidence:
  - status: 200
    url: https://heroic.com/api-documentation/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-29'
description: Heroic provides dark web monitoring and data breach detection services, helping organizations discover compromised credentials and exposed data across the internet. Their platform offers continuous scanning, real‑time alerts, and actionable remediation guidance, supporting sectors such as healthcare, financial services, retail, and government. Heroic also offers managed security services, mobile app protection, and a suite of threat intelligence tools for enterprises seeking comprehensive cyber risk management.
json_schemas:
- name: GetBreachSearchResponse
  property_count: 3
  slug: heroic-com-get-breach-search-response
- name: GetBreachesResponse
  property_count: 13
  slug: heroic-com-get-breaches-response
- name: GetV7BreachesResponse
  property_count: 13
  slug: heroic-com-get-v7-breaches-response
- name: PostV1ScanRequest
  property_count: 1
  slug: heroic-com-post-v1-scan-request
- name: PostV1ScanResponse
  property_count: 6
  slug: heroic-com-post-v1-scan-response
jsonld:
- class_count: 5
  name: Heroic Com Context
  property_count: 23
  slug: heroic-com-context
layout: provider
modified: '2026-11-29'
name: HEROIC
nav: Providers
network: true
overview: 'HEROIC is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Dark Web Monitoring, Data Breach Detection, Cybersecurity, and Threat Intelligence.


  The HEROIC catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  HEROIC''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, and 14 more developer resources.'
random_paper: 38
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: HEROIC API Rules
  rule_count: 46
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 1
  slug: heroic-com-rules
score:
  band: thin
  composite: 29.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    base: 29.1
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.98
  coverage:
    artifact_dirs: 18
    catalog_earned: 55.8
    catalog_earned_first_party: 0.0
    catalog_gap: 59.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 35.6
    contract_quality: 28.9
    developer_ergonomics: 44.2
    discoverability: 53.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 29.0
  provenance:
    conformance: first-party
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
security:
- kind: domain-security
  name: HEROIC Domain Security
  slug: heroic-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: heroic-com
tags:
- Company
- Dark Web Monitoring
- Data Breach Detection
- Cybersecurity
- Threat Intelligence
website: https://heroic.com
---
