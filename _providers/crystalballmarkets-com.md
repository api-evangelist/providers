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
  score: 30.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Crystal Ball Markets Agentic Access
  operation_count: 2
  slug: crystalballmarkets-com-agentic-access
  summary_line: 2 operations
api_count: 1
apis:
- baseURL: https://crystalballmarkets.com/markets/api/v1
  baseurl_source: declared
  description: Market quotes, exchange rates and gold prices
  name: Crystal Ball Markets Rates API
  slug: crystalballmarkets-com-rates-api
artifact_total: 6
common:
- group: other
  href: https://artifacts.apis.io/crystalballmarkets-com/capabilities/crystalballmarkets-com-capability-edges.yml
  title: Crystal Ball Markets Business Capability Map
  type: CapabilityMap
  url: capabilities/crystalballmarkets-com-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/crystalballmarkets-com/data-model/crystalballmarkets-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/crystalballmarkets-com-data-model.yml
- group: agent
  href: https://artifacts.apis.io/crystalballmarkets-com/agentic-access/crystalballmarkets-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/crystalballmarkets-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/crystalballmarkets-com/rules/crystalballmarkets-com-rules.yml
  title: ''
  type: Spectral
  url: rules/crystalballmarkets-com-rules.yml
- group: design
  href: https://artifacts.apis.io/crystalballmarkets-com/vocabulary/crystalballmarkets-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/crystalballmarkets-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/crystalballmarkets-com/errors/crystalballmarkets-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/crystalballmarkets-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/crystalballmarkets-com/conformance/crystalballmarkets-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/crystalballmarkets-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/crystalballmarkets-com/hosts/crystalballmarkets-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/crystalballmarkets-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/crystalballmarkets-com/vendors/crystalballmarkets-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/crystalballmarkets-com-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://crystalballmarkets.com/status
- group: start
  title: ''
  type: SignUp
  url: https://crystalballmarkets.com/register
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://crystalballmarkets.com/legal/privacy-policy.pdf
- group: company
  title: ''
  type: Newsroom
  url: https://crystalballmarkets.com/about-us/press
- group: auth
  href: https://artifacts.apis.io/crystalballmarkets-com/security/crystalballmarkets-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/crystalballmarkets-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://crystalballmarkets.com
- group: docs
  title: ''
  type: Documentation
  url: https://crystalballmarkets.com/markets/rates-api
- group: company
  title: ''
  type: Blog
  url: https://crystalballmarkets.com/blog
- group: operate
  title: ''
  type: Support
  url: https://crystalballmarkets.com/help
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/crystalballmarkets/documentation/60151488-cb9504be-0287-488a-a12e-3603c9f64434
created: '2026-11-17'
description: Crystal Ball Markets provides a free exchange rate and gold price API covering 60 currencies and gold prices by country, delivering over 210 market quotes. The service offers real‑time forex, metals, energy, and commodity data through a public OpenAPI 3.1 specification, enabling developers to integrate live market data into applications without authentication.
image: https://crystalballmarkets.com/assets/brand/og-default.jpg
json_schemas:
- name: QuotesFile
  property_count: 0
  slug: crystalballmarkets-com-quotes-file
- name: RatesFile
  property_count: 0
  slug: crystalballmarkets-com-rates-file
layout: provider
modified: '2026-11-17'
name: Crystal Ball Markets
nav: Providers
network: true
overview: 'Crystal Ball Markets publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Rates API. Tagged areas include Foreign Exchange, CFDs, Online broker, Leveraged Trading, and Digital options.


  The Crystal Ball Markets catalog on APIs.io includes 1 Spectral governance ruleset.


  Crystal Ball Markets'' developer surface includes signup flow, documentation, engineering blog, support, and 15 more developer resources.'
random_paper: 24
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: Crystal Ball Markets API Rules
  rule_count: 49
  severity_counts:
    error: 47
    hint: 0
    info: 1
    warn: 1
  slug: crystalballmarkets-com-rules
score:
  band: thin
  composite: 33.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.68
      facet: regulatory
      mean: 15.1
      score: 10.6
      weight: 0.15
    base: 33.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.15
  coverage:
    artifact_dirs: 18
    catalog_earned: 51.8
    catalog_earned_first_party: 0.0
    catalog_gap: 63.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 19.1
    contract_governance: 22.0
    contract_quality: 60.0
    developer_ergonomics: 18.6
    discoverability: 67.9
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 33.2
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
  name: Crystal Ball Markets Domain Security
  slug: crystalballmarkets-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: crystalballmarkets-com
tags:
- Foreign Exchange
- CFDs
- Online broker
- Leveraged Trading
- Digital options
- Cryptocurrency
- Commodity Trading
website: https://crystalballmarkets.com
---
