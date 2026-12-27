---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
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
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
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
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 39.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: adsbiq-com Agentic Access
  operation_count: 14
  slug: adsbiq-com-agentic-access
  summary_line: 14 operations
api_count: 2
apis:
- baseURL: https://api.adsbiq.com
  baseurl_source: declared
  description: The Aircraft API from adsbiq-com — 7 operation(s) for aircraft.
  name: adsbiq-com Aircraft API
  slug: adsbiq-com-aircraft-api
- baseURL: https://api.adsbiq.com
  baseurl_source: declared
  description: The Airports API from adsbiq-com — 4 operation(s) for airports.
  name: adsbiq-com Airports API
  slug: adsbiq-com-airports-api
- baseURL: https://api.adsbiq.com
  baseurl_source: declared
  description: The Flights API from adsbiq-com — 2 operation(s) for flights.
  name: adsbiq-com Flights API
  slug: adsbiq-com-flights-api
- baseURL: https://api.adsbiq.com
  baseurl_source: declared
  description: The Geographic API from adsbiq-com — 2 operation(s) for geographic.
  name: adsbiq-com Geographic API
  slug: adsbiq-com-geographic-api
- baseURL: https://api.adsbiq.com
  baseurl_source: declared
  description: The Network API from adsbiq-com — 1 operation(s) for network.
  name: adsbiq-com Network API
  slug: adsbiq-com-network-api
artifact_total: 18
common:
- group: other
  href: https://artifacts.apis.io/adsbiq-com/capabilities/adsbiq-com-capability-edges.yml
  title: adsbiq-com Business Capability Map
  type: CapabilityMap
  url: capabilities/adsbiq-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/adsbiq-com/agentic-access/adsbiq-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/adsbiq-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/adsbiq-com/rules/adsbiq-com-rules.yml
  title: ''
  type: Spectral
  url: rules/adsbiq-com-rules.yml
- group: design
  href: https://artifacts.apis.io/adsbiq-com/json-ld/adsbiq-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/adsbiq-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/adsbiq-com/vocabulary/adsbiq-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/adsbiq-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/adsbiq-com/data-model/adsbiq-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/adsbiq-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/adsbiq-com/security/adsbiq-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/adsbiq-com-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/adsbiq-com/errors/adsbiq-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/adsbiq-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/adsbiq-com/conformance/adsbiq-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/adsbiq-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/adsbiq-com/mcp/adsbiq-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/adsbiq-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/adsbiq-com/well-known/adsbiq-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/adsbiq-com-security.txt
- group: auth
  href: https://artifacts.apis.io/adsbiq-com/well-known/adsbiq-com-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/adsbiq-com-api-security.txt
- group: agent
  href: https://artifacts.apis.io/adsbiq-com/well-known/adsbiq-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/adsbiq-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/adsbiq-com/hosts/adsbiq-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/adsbiq-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/adsbiq-com/vendors/adsbiq-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/adsbiq-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://adsbiq.com/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://adsbiq.com/status
- group: operate
  title: ''
  type: Roadmap
  url: https://adsbiq.com/roadmap
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://adsbiq.com/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/adsbiq
- group: docs
  title: ''
  type: APIReference
  url: https://adsbiq.com/api/docs
- group: auth
  href: https://artifacts.apis.io/adsbiq-com/authentication/adsbiq-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/adsbiq-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/adsbiq-com/security/adsbiq-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/adsbiq-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/adsbiq-com/security/adsbiq-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/adsbiq-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://adsbiq.com/
- group: commercial
  href: https://artifacts.apis.io/adsbiq-com/terms/adsbiq-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/adsbiq-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/adsbiq-com/privacy/adsbiq-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/adsbiq-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/adsbiq-com/eligibility/adsbiq-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/adsbiq-com-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/adsbiq-com/data-license/adsbiq-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/adsbiq-com-data-license.yml
created: '2026-10-30'
description: AdsBiQ provides a comprehensive advertising intelligence platform that aggregates, normalizes, and analyzes ad campaign data across multiple channels and networks. Their API enables developers to retrieve detailed metrics, audience insights, and performance reports, facilitating data-driven marketing decisions and automated reporting workflows. The company focuses on transparency, data accuracy, and scalable solutions for agencies and enterprises.
image: https://adsbiq.com/static/og-image.png
json_schemas:
- name: Airport
  property_count: 10
  slug: adsbiq-com-airport
- name: RouteActivity
  property_count: 5
  slug: adsbiq-com-route-activity
jsonld:
- class_count: 7
  name: Adsbiq Com Context
  property_count: 45
  slug: adsbiq-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at adsbiq.com.
  name: adsbiq-com MCP Server
  slug: adsbiq-com-mcp-yml
modified: '2026-10-30'
name: adsbiq-com
nav: Providers
network: true
overview: 'adsbiq-com publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Aircraft API, Airports API, Flights API, and 2 more. Tagged areas include Advertising, Data Analytics, Marketing Technology, and Company.


  The adsbiq-com catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  adsbiq-com''s developer surface includes API reference, authentication, and 27 more developer resources.'
plans:
- name: adsbiq-com Plans Pricing
  plan_count: 0
  slug: adsbiq-com-plans-pricing
random_paper: 32
rules:
- authorship: generated
  effective_rule_count: 56
  extends:
  - spectral:oas
  name: adsbiq-com API Rules
  rule_count: 15
  severity_counts:
    error: 14
    hint: 0
    info: 1
    warn: 0
  slug: adsbiq-com-rules
score:
  band: developing
  composite: 45.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.37
      facet: regulatory
      mean: 15.1
      score: 30.9
      weight: 0.15
    base: 42.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.97
  coverage:
    artifact_dirs: 33
    catalog_earned: 57.0
    catalog_earned_first_party: 0.0
    catalog_gap: 58.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 33.3
    contract_quality: 70.4
    developer_ergonomics: 18.6
    discoverability: 70.0
    operational_transparency: 33.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 45.0
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 5
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/adsbiq-com/adsbiq-com-2026-11-03T120314.png
security:
- kind: authentication
  name: adsbiq-com Authentication
  slug: adsbiq-com-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: adsbiq-com Domain Security
  slug: adsbiq-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: adsbiq-com Vulnerability Disclosure
  slug: adsbiq-com-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: get-aircraft
  slug: adsbiq-com-get-aircraft
  url: https://artifacts.apis.io/adsbiq-com/skills/adsbiq-com-get-aircraft.md
- name: nearby-aircraft
  slug: adsbiq-com-nearby-aircraft
  url: https://artifacts.apis.io/adsbiq-com/skills/adsbiq-com-nearby-aircraft.md
- name: network-stats
  slug: adsbiq-com-network-stats
  url: https://artifacts.apis.io/adsbiq-com/skills/adsbiq-com-network-stats.md
slug: adsbiq-com
tags:
- Advertising
- Data Analytics
- Marketing Technology
- Company
website: https://adsbiq.com/
---
