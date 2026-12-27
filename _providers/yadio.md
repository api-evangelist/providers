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
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Yadio Agentic Access
  operation_count: 12
  slug: yadio-agentic-access
  summary_line: 12 operations
api_count: 1
apis:
- baseURL: https://api.yadio.io
  baseurl_source: declared
  description: Endpoint for currency conversion.
  name: Yadio Conversion API
  slug: yadio-conversion-api
- baseURL: https://api.yadio.io
  baseurl_source: declared
  description: Endpoints for retrieving historical, daily, and comparison data.
  name: Yadio Historical API
  slug: yadio-historical-api
- baseURL: https://api.yadio.io
  baseurl_source: declared
  description: Endpoints related to the P2P market.
  name: Yadio Market API
  slug: yadio-market-api
- baseURL: https://api.yadio.io
  baseurl_source: declared
  description: Endpoints for retrieving API metadata like available currencies.
  name: Yadio Metadata API
  slug: yadio-metadata-api
- baseURL: https://api.yadio.io
  baseurl_source: declared
  description: Endpoints for retrieving exchange rates.
  name: Yadio Rates API
  slug: yadio-rates-api
- baseURL: https://api.yadio.io
  baseurl_source: declared
  description: Utility endpoints.
  name: Yadio Utilities API
  slug: yadio-utilities-api
artifact_total: 10
common:
- group: other
  href: https://artifacts.apis.io/yadio/capabilities/yadio-capability-edges.yml
  title: Yadio Business Capability Map
  type: CapabilityMap
  url: capabilities/yadio-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/yadio/agentic-access/yadio-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/yadio-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/yadio/rules/yadio-rules.yml
  title: ''
  type: Spectral
  url: rules/yadio-rules.yml
- group: design
  href: https://artifacts.apis.io/yadio/vocabulary/yadio-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/yadio-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/yadio/errors/yadio-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/yadio-problem-types.yml
- group: design
  href: https://artifacts.apis.io/yadio/conformance/yadio-conformance.yml
  title: ''
  type: Conformance
  url: conformance/yadio-conformance.yml
- group: other
  href: https://artifacts.apis.io/yadio/hosts/yadio-hosts.yml
  title: ''
  type: Hosts
  url: hosts/yadio-hosts.yml
- group: other
  href: https://artifacts.apis.io/yadio/vendors/yadio-vendors.yml
  title: ''
  type: Vendors
  url: vendors/yadio-vendors.yml
- group: build
  href: https://artifacts.apis.io/yadio/packages/yadio-packages.yml
  title: ''
  type: SDKs
  url: packages/yadio-packages.yml
- group: build
  href: https://artifacts.apis.io/yadio/packages/yadio-packages.yml
  title: ''
  type: Packages
  url: packages/yadio-packages.yml
- group: auth
  href: https://artifacts.apis.io/yadio/security/yadio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/yadio-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://yadio.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.yadio.io/
- group: docs
  title: ''
  type: APIReference
  url: https://yadio.io/api.html
- group: operate
  title: ''
  type: StatusPage
  url: https://status.yadio.io/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://yadio.io/privacy.html
- group: commercial
  title: ''
  type: TermsOfService
  url: https://yadio.io/terms.html
created: '2026-11-16'
description: Yadio provides real‑time exchange rates and financial data for Argentine pesos, US dollars, Bitcoin, gold, silver, and other assets. The platform offers a simple web interface and a public API that delivers market, historical, and conversion information. Services include live market quotes, historical charts, currency conversion tools, and a status page. Yadio aims to make financial data accessible and transparent for developers and end‑users alike.
json_schemas:
- name: timestamp
  property_count: 0
  slug: yadio-timestamp
layout: provider
modified: '2026-11-16'
name: Yadio
nav: Providers
network: true
overview: 'Yadio publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 6 APIs, including Conversion API, Historical API, Market API, and 3 more. Tagged areas include Company.


  The Yadio catalog on APIs.io includes 1 Spectral governance ruleset.


  Yadio''s developer surface includes documentation, API reference, and 15 more developer resources.'
random_paper: 14
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: Yadio API Rules
  rule_count: 53
  severity_counts:
    error: 51
    hint: 0
    info: 1
    warn: 1
  slug: yadio-rules
score:
  band: thin
  composite: 34.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 15.1
      score: 13.1
      weight: 0.15
    base: 34.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.37
  coverage:
    artifact_dirs: 16
    catalog_earned: 41.2
    catalog_earned_first_party: 0.0
    catalog_gap: 58.9
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.8
    contract_governance: 22.0
    contract_quality: 56.5
    developer_ergonomics: 23.3
    discoverability: 53.6
    operational_transparency: 7.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 34.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: domain-security
  name: Yadio Domain Security
  slug: yadio-domain-security
  summary_line: TLSv1.3
slug: yadio
tags:
- Company
website: https://yadio.io/
---
