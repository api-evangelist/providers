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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 34.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: s&box Watch Agentic Access
  operation_count: 11
  slug: sbox-watch-agentic-access
  summary_line: 11 operations
api_count: 1
apis:
- baseURL: https://sbox.watch
  baseurl_source: declared
  description: The Analytics API from s&box Watch — 3 operation(s) for analytics.
  name: s&box Watch Analytics API
  slug: sbox-watch-analytics-api
- baseURL: https://sbox.watch
  baseurl_source: declared
  description: The Public data API from s&box Watch — 8 operation(s) for public data.
  name: s&box Watch Public data API
  slug: sbox-watch-public-data-api
artifact_total: 12
common:
- group: other
  href: https://artifacts.apis.io/sbox-watch/capabilities/sbox-watch-capability-edges.yml
  title: s&box Watch Business Capability Map
  type: CapabilityMap
  url: capabilities/sbox-watch-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/sbox-watch/agentic-access/sbox-watch-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/sbox-watch-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/sbox-watch/rules/sbox-watch-rules.yml
  title: ''
  type: Spectral
  url: rules/sbox-watch-rules.yml
- group: design
  href: https://artifacts.apis.io/sbox-watch/json-ld/sbox-watch-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/sbox-watch-context.jsonld
- group: design
  href: https://artifacts.apis.io/sbox-watch/vocabulary/sbox-watch-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/sbox-watch-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/sbox-watch/data-model/sbox-watch-data-model.yml
  title: ''
  type: DataModel
  url: data-model/sbox-watch-data-model.yml
- group: design
  href: https://artifacts.apis.io/sbox-watch/errors/sbox-watch-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/sbox-watch-problem-types.yml
- group: design
  href: https://artifacts.apis.io/sbox-watch/conformance/sbox-watch-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sbox-watch-conformance.yml
- group: agent
  href: https://artifacts.apis.io/sbox-watch/llms/sbox-watch-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sbox-watch-llms.txt
- group: agent
  href: https://artifacts.apis.io/sbox-watch/well-known/sbox-watch-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sbox-watch-well-known.yml
- group: other
  href: https://artifacts.apis.io/sbox-watch/hosts/sbox-watch-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sbox-watch-hosts.yml
- group: other
  href: https://artifacts.apis.io/sbox-watch/vendors/sbox-watch-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sbox-watch-vendors.yml
- group: start
  title: ''
  type: Sandbox
  url: https://sbox.watch/games/facepunch/sandbox/
- group: auth
  href: https://artifacts.apis.io/sbox-watch/security/sbox-watch-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sbox-watch-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sbox.watch/
- group: company
  title: ''
  type: Blog
  url: https://sbox.watch/blog/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sbox.watch/privacy/
- group: docs
  title: ''
  type: APIReference
  url: https://sbox.watch/api-docs
- group: operate
  title: ''
  type: Support
  url: https://sbox.watch/support
created: '2026-11-23'
description: s&box Watch is a real‑time analytics platform for the s&box game ecosystem. It tracks live player counts, game popularity, server activity, and provides detailed statistics on public games, maps, addons, and servers. The site offers dashboards, rankings, and historical data to help developers, community members, and enthusiasts understand trends within the s&box community.
image: https://sbox.watch/social-sharing-image/@@images/image-0-18e41174b7c7fc0d36ffffa8938b6804.png
json_schemas:
- name: ActivityHistory
  property_count: 10
  slug: sbox-watch-activity-history
- name: Dashboard
  property_count: 16
  slug: sbox-watch-dashboard
- name: OrganizationDirectory
  property_count: 11
  slug: sbox-watch-organization-directory
- name: PackageAnalyticsReport
  property_count: 12
  slug: sbox-watch-package-analytics-report
- name: PackageDetail
  property_count: 36
  slug: sbox-watch-package-detail
- name: ServerDetail
  property_count: 18
  slug: sbox-watch-server-detail
jsonld:
- class_count: 44
  name: Sbox Watch Context
  property_count: 219
  slug: sbox-watch-context
layout: provider
modified: '2026-11-23'
name: s&box Watch
nav: Providers
network: true
overview: 's&box Watch publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Analytics API and Public data API. Tagged areas include Gaming, Analytics, Real-Time, Community, and Sandbox.


  The s&box Watch catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  s&box Watch''s developer surface includes sandbox, engineering blog, API reference, support, and 15 more developer resources.'
random_paper: 24
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: s&box Watch API Rules
  rule_count: 44
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 4
  slug: sbox-watch-rules
score:
  band: thin
  composite: 35.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.68
      facet: regulatory
      mean: 15.1
      score: 10.6
      weight: 0.15
    base: 36.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.94
  coverage:
    artifact_dirs: 21
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 37.3
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.4
    contract_governance: 22.0
    contract_quality: 71.7
    developer_ergonomics: 20.9
    discoverability: 83.9
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 35.9
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 2
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: domain-security
  name: s&box Watch Domain Security
  slug: sbox-watch-domain-security
  summary_line: TLSv1.3 · DMARC
slug: sbox-watch
tags:
- Gaming
- Analytics
- Real-Time
- Community
- Sandbox
website: https://sbox.watch/
---
