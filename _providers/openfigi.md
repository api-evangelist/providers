---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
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
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: false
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: OpenFIGI Agentic Access
  operation_count: 4
  slug: openfigi-agentic-access
  summary_line: 4 operations · 3 acting
api_count: 1
apis:
- baseURL: https://api.openfigi.com
  baseurl_source: declared
  description: The Filter API from OpenFIGI — 1 operation(s) for filter.
  name: OpenFIGI Filter API
  phrasing_intents:
  - id: postFilter
    intent: Search for FIGIs by keyword
    question: How do I find FIGIs for a company by name?
  phrasing_ops: 1
  slug: openfigi-filter-api
- baseURL: https://api.openfigi.com
  baseurl_source: declared
  description: The Mapping API from OpenFIGI — 2 operation(s) for mapping.
  name: OpenFIGI Mapping API
  phrasing_intents:
  - id: postMapping
    intent: Map third-party IDs to FIGIs
    question: How do I turn a ticker or ISIN into a FIGI?
  - id: getMappingValuesByKey
    intent: List possible values for a mapping field
    question: What values can a mapping field take?
  phrasing_ops: 2
  slug: openfigi-mapping-api
- baseURL: https://api.openfigi.com
  baseurl_source: declared
  description: The Search API from OpenFIGI — 1 operation(s) for search.
  name: OpenFIGI Search API
  phrasing_intents:
  - id: postSearch
    intent: Search for FIGI identifiers
    question: How do I find the FIGI for a company by name?
  phrasing_ops: 1
  slug: openfigi-search-api
artifact_total: 14
collections:
- collection_type: open
  name: OpenFIGI Filter API
  slug: open-openfigi-filter-api
- collection_type: open
  name: OpenFIGI Filter Mapping API
  slug: open-openfigi-mapping-api
- collection_type: open
  name: OpenFIGI Filter Search API
  slug: open-openfigi-search-api
- collection_type: open
  name: OpenFIGI API
  slug: open-openfigi
common:
- group: other
  href: https://artifacts.apis.io/openfigi/capabilities/openfigi-capability-edges.yml
  title: OpenFIGI Business Capability Map
  type: CapabilityMap
  url: capabilities/openfigi-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/openfigi/plans/openfigi-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/openfigi-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/openfigi/rate-limits/openfigi-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/openfigi-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/openfigi/finops/openfigi-finops.yml
  title: ''
  type: FinOps
  url: finops/openfigi-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.openfigi.com/
- group: agent
  href: https://artifacts.apis.io/openfigi/agentic-access/openfigi-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/openfigi-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/openfigi/security/openfigi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/openfigi-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/openfigi/authentication/openfigi-authentication.yml
  title: ''
  type: Authentication
  url: authentication/openfigi-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/OpenFIGI
- group: company
  title: ''
  type: About
  url: https://www.openfigi.com/about
- group: company
  title: ''
  type: News
  url: https://www.openfigi.com/about/news
- group: start
  title: ''
  type: Login
  url: https://www.openfigi.com/user/login
- group: start
  title: ''
  type: Signup
  url: https://www.openfigi.com/user/signup
- group: operate
  title: ''
  type: Contact
  url: https://www.openfigi.com/feedback
- group: operate
  title: ''
  type: FAQ
  url: https://www.openfigi.com/docs/faqs
- group: company
  title: ''
  type: Blog
  url: https://www.openfigi.com/about/news
created: 2024-09-27 00:00:00+00:00
description: OpenFIGI is your entry point to multiple tools for identifying, mapping and requesting a free Financial Instrument Global Identifier (FIGI). OpenFIGI is an open system for identifying instruments globally across all asset classes. Combining the FIGI with additional descriptive meta-data, firms are able to link fragmented proprietary symbologies, fill the gaps that remain to create a data lineage, streamline the trade workflow and reduce operational risk.
finops:
- has_sources: false
  method: generated
  name: OpenFIGI Finops
  primary_unit: request
  service_category: API
  slug: openfigi-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/openfigi.png
layout: provider
modified: '2026-05-19'
name: OpenFIGI
nav: Providers
network: true
overview: 'OpenFIGI publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Filter API, Mapping API, and Search API. Tagged areas include Finance and Instruments.


  The OpenFIGI catalog on APIs.io includes 1 Spectral governance ruleset.


  OpenFIGI''s developer surface includes authentication, product news, signup flow, FAQ, engineering blog, and 11 more developer resources.'
plans:
- name: OpenFIGI Plans Pricing
  plan_count: 3
  slug: openfigi-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 5
  name: OpenFIGI Rate Limits
  slug: openfigi-rate-limits
rules:
- authorship: generated
  effective_rule_count: 109
  extends:
  - spectral:oas
  name: OpenFIGI API Rules
  rule_count: 68
  severity_counts:
    error: 66
    hint: 0
    info: 1
    warn: 1
  slug: openfigi-rules
score:
  band: thin
  composite: 34.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.93
      facet: regulatory
      mean: 15.1
      score: 8.9
      weight: 0.15
    - against: peer mean
      contribution: 2.07
      facet: upsert
      mean: 7.06
      score: 27.8
      weight: 0.1
    base: 33.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.75
  coverage:
    artifact_dirs: 18
    catalog_earned: 42.5
    catalog_earned_first_party: 0.0
    catalog_gap: 72.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 13.6
    contract_quality: 65.9
    developer_ergonomics: 23.3
    discoverability: 58.9
    operational_transparency: 11.9
  previous_composite: 34.7
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 3
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 27.8
screenshot: https://apis.io/screenshots/openfigi/openfigi-2026-06-20T191005.png
security:
- kind: authentication
  name: OpenFIGI Authentication
  slug: openfigi-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: OpenFIGI Domain Security
  slug: openfigi-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: openfigi
tags:
- Finance
- Instruments
website: https://www.openfigi.com/
---
