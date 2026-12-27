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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: documented
    error_semantics: derived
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 22.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Kossin Labs Agentic Access
  operation_count: 7
  slug: kossinlabs-com-agentic-access
  summary_line: 7 operations
api_count: 1
apis:
- baseURL: https://api.kossinlabs.com
  baseurl_source: declared
  description: The Auctions API from Kossin Labs — 1 operation(s) for auctions.
  name: Kossin Labs Auctions API
  slug: kossinlabs-com-auctions-api
- baseURL: https://api.kossinlabs.com
  baseurl_source: declared
  description: The Health API from Kossin Labs — 1 operation(s) for health.
  name: Kossin Labs Health API
  slug: kossinlabs-com-health-api
- baseURL: https://api.kossinlabs.com
  baseurl_source: declared
  description: The Keys API from Kossin Labs — 1 operation(s) for keys.
  name: Kossin Labs Keys API
  slug: kossinlabs-com-keys-api
- baseURL: https://api.kossinlabs.com
  baseurl_source: declared
  description: The Latest API from Kossin Labs — 1 operation(s) for latest.
  name: Kossin Labs Latest API
  slug: kossinlabs-com-latest-api
- baseURL: https://api.kossinlabs.com
  baseurl_source: declared
  description: The Prices API from Kossin Labs — 1 operation(s) for prices.
  name: Kossin Labs Prices API
  slug: kossinlabs-com-prices-api
- baseURL: https://api.kossinlabs.com
  baseurl_source: declared
  description: The Reports API from Kossin Labs — 1 operation(s) for reports.
  name: Kossin Labs Reports API
  slug: kossinlabs-com-reports-api
- baseURL: https://api.kossinlabs.com
  baseurl_source: declared
  description: The Sample API from Kossin Labs — 1 operation(s) for sample.
  name: Kossin Labs Sample API
  slug: kossinlabs-com-sample-api
artifact_total: 11
common:
- group: other
  href: https://artifacts.apis.io/kossinlabs-com/capabilities/kossinlabs-com-capability-edges.yml
  title: Kossin Labs Business Capability Map
  type: CapabilityMap
  url: capabilities/kossinlabs-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/kossinlabs-com/agentic-access/kossinlabs-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/kossinlabs-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/kossinlabs-com/rules/kossinlabs-com-rules.yml
  title: ''
  type: Spectral
  url: rules/kossinlabs-com-rules.yml
- group: design
  href: https://artifacts.apis.io/kossinlabs-com/errors/kossinlabs-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/kossinlabs-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/kossinlabs-com/conformance/kossinlabs-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/kossinlabs-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/kossinlabs-com/well-known/kossinlabs-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kossinlabs-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/kossinlabs-com/hosts/kossinlabs-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kossinlabs-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/kossinlabs-com/vendors/kossinlabs-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/kossinlabs-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://kossinlabs.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://kossinlabs.com/privacy
- group: auth
  href: https://artifacts.apis.io/kossinlabs-com/authentication/kossinlabs-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/kossinlabs-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/kossinlabs-com/security/kossinlabs-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kossinlabs-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kossinlabs.com/apis.json
- group: docs
  title: ''
  type: Documentation
  url: https://api.kossinlabs.com/docs
created: '2026-11-22'
description: Kossin Labs provides a US Cattle Auction Reports API that normalizes USDA AMS cattle auction data into a clean JSON API. The service offers free tier access with an API key, delivering price lots by class, state, weight, and barn. It also supplies Google Sheets and Excel formats, and includes documentation, quickstart examples, and open-source client libraries.
layout: provider
modified: '2026-11-22'
name: Kossin Labs
nav: Providers
network: true
overview: 'Kossin Labs publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Auctions API, Health API, Keys API, and 4 more. Tagged areas include Cattle, Livestock, Agriculture, USDA, and auction prices.


  The Kossin Labs catalog on APIs.io includes 1 Spectral governance ruleset.


  Kossin Labs'' developer surface includes authentication, documentation, and 12 more developer resources.'
random_paper: 5
rules:
- authorship: generated
  effective_rule_count: 72
  extends:
  - spectral:oas
  name: Kossin Labs API Rules
  rule_count: 31
  severity_counts:
    error: 29
    hint: 0
    info: 1
    warn: 1
  slug: kossinlabs-com-rules
score:
  band: thin
  composite: 29.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.38
      facet: regulatory
      mean: 15.1
      score: 17.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 29.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.07
  coverage:
    artifact_dirs: 16
    catalog_earned: 39.5
    catalog_earned_first_party: 0.0
    catalog_gap: 75.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 46.4
    developer_ergonomics: 20.9
    discoverability: 80.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 29.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/kossinlabs-com/kossinlabs-com-2026-12-08T223409.png
security:
- kind: authentication
  name: Kossin Labs Authentication
  slug: kossinlabs-com-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Kossin Labs Domain Security
  slug: kossinlabs-com-domain-security
  summary_line: TLSv1.3
slug: kossinlabs-com
tags:
- Cattle
- Livestock
- Agriculture
- USDA
- auction prices
website: https://kossinlabs.com/apis.json
---
