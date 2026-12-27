---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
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
    dry_run_mode: na
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: false
    idempotency: na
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
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 40.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Obsidian Agentic Access
  operation_count: 36
  slug: obsidianri-com-agentic-access
  summary_line: 36 operations
api_count: 1
apis:
- baseURL: https://api.obsidianri.com
  baseurl_source: declared
  description: The enforcement API from Obsidian — 1 operation(s) for enforcement.
  name: Obsidian Enforcement API
  slug: obsidianri-com-enforcement-api
- baseURL: https://api.obsidianri.com
  baseurl_source: declared
  description: The health API from Obsidian — 2 operation(s) for health.
  name: Obsidian Health API
  slug: obsidianri-com-health-api
- baseURL: https://api.obsidianri.com
  baseurl_source: declared
  description: The monitoring API from Obsidian — 2 operation(s) for monitoring.
  name: Obsidian Monitoring API
  slug: obsidianri-com-monitoring-api
- baseURL: https://api.obsidianri.com
  baseurl_source: declared
  description: The news API from Obsidian — 5 operation(s) for news.
  name: Obsidian News API
  slug: obsidianri-com-news-api
- baseURL: https://api.obsidianri.com
  baseurl_source: declared
  description: The reference API from Obsidian — 6 operation(s) for reference.
  name: Obsidian Reference API
  slug: obsidianri-com-reference-api
- baseURL: https://api.obsidianri.com
  baseurl_source: declared
  description: The regulatory API from Obsidian — 1 operation(s) for regulatory.
  name: Obsidian Regulatory API
  slug: obsidianri-com-regulatory-api
- baseURL: https://api.obsidianri.com
  baseurl_source: declared
  description: The standards API from Obsidian — 1 operation(s) for standards.
  name: Obsidian Standards API
  slug: obsidianri-com-standards-api
artifact_total: 19
common:
- group: other
  href: https://artifacts.apis.io/obsidianri-com/capabilities/obsidianri-com-capability-edges.yml
  title: Obsidian Business Capability Map
  type: CapabilityMap
  url: capabilities/obsidianri-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/obsidianri-com/agentic-access/obsidianri-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/obsidianri-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/obsidianri-com/plans/obsidianri-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/obsidianri-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/obsidianri-com/rules/obsidianri-com-rules.yml
  title: ''
  type: Spectral
  url: rules/obsidianri-com-rules.yml
- group: design
  href: https://artifacts.apis.io/obsidianri-com/json-ld/obsidianri-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/obsidianri-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/obsidianri-com/vocabulary/obsidianri-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/obsidianri-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/obsidianri-com/data-model/obsidianri-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/obsidianri-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/obsidianri-com/authentication/obsidianri-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/obsidianri-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/obsidianri-com/errors/obsidianri-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/obsidianri-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/obsidianri-com/conformance/obsidianri-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/obsidianri-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/obsidianri-com/llms/obsidianri-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/obsidianri-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/obsidianri-com/well-known/obsidianri-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/obsidianri-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/obsidianri-com/hosts/obsidianri-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/obsidianri-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/obsidianri-com/vendors/obsidianri-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/obsidianri-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://obsidianri.com/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://obsidianri.com/status
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://obsidianri.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://obsidianri.com/pricing
- group: start
  title: ''
  type: Login
  url: https://obsidianri.com/login
- group: company
  title: ''
  type: Blog
  url: https://obsidianri.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://obsidianri.com/docs/quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://dev.obsidianri.com/
- group: auth
  href: https://artifacts.apis.io/obsidianri-com/security/obsidianri-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/obsidianri-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://obsidianri.com/
created: '2026-11-19'
description: Obsidian provides a real‑time regulatory intelligence platform that continuously monitors official regulatory sources worldwide, verifies every change, and alerts teams with actionable insights. Their services include regulatory mapping, managed monitoring, and impact studies, delivering fixed‑price, fast‑turnaround solutions for enterprises needing compliance visibility across industries and jurisdictions.
image: https://obsidianri.com/static/img/brand/og-image.jpg
json_schemas:
- name: Framework
  property_count: 6
  slug: obsidianri-com-framework
- name: Industry
  property_count: 7
  slug: obsidianri-com-industry
- name: NewsItem
  property_count: 39
  slug: obsidianri-com-news-item
- name: NewsListResponse
  property_count: 3
  slug: obsidianri-com-news-list-response
- name: NewsStatsResponse
  property_count: 7
  slug: obsidianri-com-news-stats-response
- name: Source
  property_count: 6
  slug: obsidianri-com-source
jsonld:
- class_count: 13
  name: Obsidianri Com Context
  property_count: 78
  slug: obsidianri-com-context
layout: provider
modified: '2026-11-19'
name: Obsidian
nav: Providers
network: true
overview: 'Obsidian publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Enforcement API, Health API, Monitoring API, and 4 more. Tagged areas include Regulatory, Intelligence, Compliance, Monitoring, and Mapping.


  The Obsidian catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Obsidian''s developer surface includes authentication, pricing, engineering blog, getting-started guide, documentation, and 19 more developer resources.'
plans:
- name: Obsidian Plans Pricing
  plan_count: 6
  slug: obsidianri-com-plans-pricing
random_paper: 24
rules:
- authorship: generated
  effective_rule_count: 78
  extends:
  - spectral:oas
  name: Obsidian API Rules
  rule_count: 37
  severity_counts:
    error: 34
    hint: 0
    info: 1
    warn: 2
  slug: obsidianri-com-rules
score:
  band: developing
  composite: 46.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 45.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.27
  coverage:
    artifact_dirs: 24
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 57.7
    developer_ergonomics: 34.9
    discoverability: 73.2
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 46.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: Obsidian Authentication
  slug: obsidianri-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Obsidian Domain Security
  slug: obsidianri-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: obsidianri-com
tags:
- Regulatory
- Intelligence
- Compliance
- Monitoring
- Mapping
website: https://obsidianri.com/
---
