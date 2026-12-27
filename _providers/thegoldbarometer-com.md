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
    agent_card: flavored
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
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
  score: 19.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: The Gold Barometer Agentic Access
  operation_count: 3
  slug: thegoldbarometer-com-agentic-access
  summary_line: 3 operations
api_count: 1
apis:
- baseURL: https://thegoldbarometer.com
  baseurl_source: declared
  description: The Data API from The Gold Barometer — 3 operation(s) for data.
  name: The Gold Barometer Data API
  slug: thegoldbarometer-com-data-api
artifact_total: 7
common:
- group: other
  href: https://artifacts.apis.io/thegoldbarometer-com/capabilities/thegoldbarometer-com-capability-edges.yml
  title: The Gold Barometer Business Capability Map
  type: CapabilityMap
  url: capabilities/thegoldbarometer-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/thegoldbarometer-com/agentic-access/thegoldbarometer-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/thegoldbarometer-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/thegoldbarometer-com/rules/thegoldbarometer-com-rules.yml
  title: ''
  type: Spectral
  url: rules/thegoldbarometer-com-rules.yml
- group: design
  href: https://artifacts.apis.io/thegoldbarometer-com/json-ld/thegoldbarometer-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/thegoldbarometer-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/thegoldbarometer-com/vocabulary/thegoldbarometer-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/thegoldbarometer-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/thegoldbarometer-com/data-model/thegoldbarometer-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/thegoldbarometer-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/thegoldbarometer-com/conformance/thegoldbarometer-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/thegoldbarometer-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/thegoldbarometer-com/llms/thegoldbarometer-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/thegoldbarometer-com-llms.txt
- group: other
  href: https://artifacts.apis.io/thegoldbarometer-com/a2a/thegoldbarometer-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/thegoldbarometer-com-a2a.yml
- group: other
  href: https://artifacts.apis.io/thegoldbarometer-com/hosts/thegoldbarometer-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/thegoldbarometer-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/thegoldbarometer-com/vendors/thegoldbarometer-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/thegoldbarometer-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://thegoldbarometer.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://thegoldbarometer.com/privacy/
- group: company
  title: ''
  type: Newsroom
  url: https://thegoldbarometer.com/press/
- group: auth
  href: https://artifacts.apis.io/thegoldbarometer-com/security/thegoldbarometer-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/thegoldbarometer-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://thegoldbarometer.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/thegoldbarometer
created: '2026-11-25'
description: The Gold Barometer provides daily gold market analysis, offering a barometer score that reflects market conditions. Founded in August 2026, it aggregates data on gold prices, economic indicators, and investor sentiment to help users decide whether to buy gold. The service publishes an OpenAPI spec for its score endpoint and maintains transparency through privacy and terms pages. It is operated by Marc Pavageau and hosts its code on GitHub.
image: https://thegoldbarometer.com/og-default.png
json_schemas:
- name: HistoryRow
  property_count: 6
  slug: thegoldbarometer-com-history-row
- name: Latest
  property_count: 15
  slug: thegoldbarometer-com-latest
jsonld:
- class_count: 3
  name: Thegoldbarometer Com Context
  property_count: 31
  slug: thegoldbarometer-com-context
layout: provider
modified: '2026-11-25'
name: The Gold Barometer
nav: Providers
network: true
overview: 'The Gold Barometer publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Data API. Tagged areas include Company, Gold, Markets, Data, and Analytics.


  The The Gold Barometer catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.'
random_paper: 28
rules:
- authorship: generated
  effective_rule_count: 82
  extends:
  - spectral:oas
  name: The Gold Barometer API Rules
  rule_count: 41
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 1
  slug: thegoldbarometer-com-rules
score:
  band: thin
  composite: 32.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.05
      facet: regulatory
      mean: 15.1
      score: 15.4
      weight: 0.15
    base: 32.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.74
  coverage:
    artifact_dirs: 21
    catalog_earned: 59.8
    catalog_earned_first_party: 0.0
    catalog_gap: 40.3
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.8
    contract_governance: 22.0
    contract_quality: 59.9
    developer_ergonomics: 0.0
    discoverability: 75.0
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 32.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: domain-security
  name: The Gold Barometer Domain Security
  slug: thegoldbarometer-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: thegoldbarometer-com
tags:
- Company
- Gold
- Markets
- Data
- Analytics
website: https://thegoldbarometer.com/
---
