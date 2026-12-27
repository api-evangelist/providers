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
    agent_card: conformant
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
    error_semantics: false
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
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: full
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 38.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Sober Bars Agentic Access
  operation_count: 2
  slug: soberbars-fyi-agentic-access
  summary_line: 2 operations
api_count: 1
apis:
- baseURL: https://soberbars.fyi/api/v1
  baseurl_source: declared
  description: The Listings API from Sober Bars — 2 operation(s) for listings.
  name: Sober Bars Listings API
  slug: soberbars-fyi-listings-api
artifact_total: 9
common:
- group: other
  href: https://artifacts.apis.io/soberbars-fyi/capabilities/soberbars-fyi-capability-edges.yml
  title: Sober Bars Business Capability Map
  type: CapabilityMap
  url: capabilities/soberbars-fyi-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/soberbars-fyi/vocabulary/soberbars-fyi-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/soberbars-fyi-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/soberbars-fyi/data-model/soberbars-fyi-data-model.yml
  title: ''
  type: DataModel
  url: data-model/soberbars-fyi-data-model.yml
- group: agent
  href: https://artifacts.apis.io/soberbars-fyi/agentic-access/soberbars-fyi-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/soberbars-fyi-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/soberbars-fyi/rules/soberbars-fyi-rules.yml
  title: ''
  type: Spectral
  url: rules/soberbars-fyi-rules.yml
- group: auth
  href: https://artifacts.apis.io/soberbars-fyi/security/soberbars-fyi-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/soberbars-fyi-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/soberbars-fyi/conformance/soberbars-fyi-conformance.yml
  title: ''
  type: Conformance
  url: conformance/soberbars-fyi-conformance.yml
- group: agent
  href: https://artifacts.apis.io/soberbars-fyi/llms/soberbars-fyi-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/soberbars-fyi-llms.txt
- group: other
  href: https://artifacts.apis.io/soberbars-fyi/a2a/soberbars-fyi-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/soberbars-fyi-a2a.yml
- group: auth
  href: https://artifacts.apis.io/soberbars-fyi/well-known/soberbars-fyi-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/soberbars-fyi-security.txt
- group: agent
  href: https://artifacts.apis.io/soberbars-fyi/well-known/soberbars-fyi-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/soberbars-fyi-well-known.yml
- group: other
  href: https://artifacts.apis.io/soberbars-fyi/hosts/soberbars-fyi-hosts.yml
  title: ''
  type: Hosts
  url: hosts/soberbars-fyi-hosts.yml
- group: other
  href: https://artifacts.apis.io/soberbars-fyi/vendors/soberbars-fyi-vendors.yml
  title: ''
  type: Vendors
  url: vendors/soberbars-fyi-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://soberbars.fyi/support
- group: company
  title: ''
  type: Newsroom
  url: https://soberbars.fyi/news
- group: auth
  href: https://artifacts.apis.io/soberbars-fyi/security/soberbars-fyi-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/soberbars-fyi-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/soberbars-fyi/security/soberbars-fyi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/soberbars-fyi-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://soberbars.fyi
- group: docs
  title: ''
  type: Documentation
  url: https://soberbars.fyi/developers
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://soberbars.fyi/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://soberbars.fyi/terms
created: '2026-11-16'
description: Sober Bars is a directory of alcohol‑free bars and bottle shops worldwide. It aggregates venue listings, hours, menus and alcohol policies, providing free read‑only JSON access via its public API. Data is sourced from hand‑checked venue websites and OpenStreetMap, updated manually. The service aims to help users find and compare non‑alcoholic venues across cities.
image: https://soberbars.fyi/og
json_schemas:
- name: ListingItem
  property_count: 0
  slug: soberbars-fyi-listing-item
- name: Listing
  property_count: 0
  slug: soberbars-fyi-listing
- name: Meta
  property_count: 0
  slug: soberbars-fyi-meta
- name: Page
  property_count: 0
  slug: soberbars-fyi-page
layout: provider
modified: '2026-11-16'
name: Sober Bars
nav: Providers
network: true
overview: 'Sober Bars publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Listings API. Tagged areas include Venue Directory, Alcohol‑free Bars, Non‑alcoholic Bottle Shops, City Listings, and Guides.


  The Sober Bars catalog on APIs.io includes 1 Spectral governance ruleset.


  Sober Bars'' developer surface includes support, documentation, and 19 more developer resources.'
random_paper: 16
rules:
- authorship: generated
  effective_rule_count: 79
  extends:
  - spectral:oas
  name: Sober Bars API Rules
  rule_count: 38
  severity_counts:
    error: 36
    hint: 0
    info: 1
    warn: 1
  slug: soberbars-fyi-rules
score:
  band: thin
  composite: 36.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.71
      facet: regulatory
      mean: 15.1
      score: 26.5
      weight: 0.15
    base: 34.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.59
  coverage:
    artifact_dirs: 20
    catalog_earned: 51.8
    catalog_earned_first_party: 0.0
    catalog_gap: 48.3
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.8
    contract_governance: 22.0
    contract_quality: 50.7
    developer_ergonomics: 14.0
    discoverability: 85.7
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 36.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: domain-security
  name: Sober Bars Domain Security
  slug: soberbars-fyi-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Sober Bars Vulnerability Disclosure
  slug: soberbars-fyi-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: soberbars-fyi
tags:
- Venue Directory
- Alcohol‑free Bars
- Non‑alcoholic Bottle Shops
- City Listings
- Guides
- Tools
website: https://soberbars.fyi
---
