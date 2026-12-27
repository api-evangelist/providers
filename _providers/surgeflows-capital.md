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
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: derived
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 25.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: SurgeFlow Public Data API Agentic Access
  operation_count: 7
  slug: surgeflows-capital-agentic-access
  summary_line: 7 operations
api_count: 1
apis:
- baseURL: https://surgeflows.capital
  baseurl_source: declared
  description: Company previews and company lists for the covered markets.
  name: SurgeFlow Public Data API Companies API
  slug: surgeflows-capital-companies-api
- baseURL: https://surgeflows.capital
  baseurl_source: declared
  description: API discovery documents and the public data manifest.
  name: SurgeFlow Public Data API Meta API
  slug: surgeflows-capital-meta-api
- baseURL: https://surgeflows.capital
  baseurl_source: declared
  description: Small dated JSON answers and chart series for public research pages.
  name: SurgeFlow Public Data API Signature API
  slug: surgeflows-capital-signature-api
- baseURL: https://surgeflows.capital
  baseurl_source: declared
  description: Cacheable public research snapshots in JSON or CSV format.
  name: SurgeFlow Public Data API Snapshots API
  slug: surgeflows-capital-snapshots-api
artifact_total: 9
common:
- group: other
  href: https://artifacts.apis.io/surgeflows-capital/capabilities/surgeflows-capital-capability-edges.yml
  title: SurgeFlow Public Data API Business Capability Map
  type: CapabilityMap
  url: capabilities/surgeflows-capital-capability-edges.yml
- group: auth
  title: ''
  type: Security
  url: https://surgeflows.capital/api-docs
- group: agent
  href: https://artifacts.apis.io/surgeflows-capital/agentic-access/surgeflows-capital-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/surgeflows-capital-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/surgeflows-capital/rules/surgeflows-capital-rules.yml
  title: ''
  type: Spectral
  url: rules/surgeflows-capital-rules.yml
- group: design
  href: https://artifacts.apis.io/surgeflows-capital/vocabulary/surgeflows-capital-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/surgeflows-capital-vocabulary.yml
- group: auth
  href: https://artifacts.apis.io/surgeflows-capital/authentication/surgeflows-capital-authentication.yml
  title: ''
  type: Authentication
  url: authentication/surgeflows-capital-authentication.yml
- group: design
  href: https://artifacts.apis.io/surgeflows-capital/errors/surgeflows-capital-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/surgeflows-capital-problem-types.yml
- group: design
  href: https://artifacts.apis.io/surgeflows-capital/conformance/surgeflows-capital-conformance.yml
  title: ''
  type: Conformance
  url: conformance/surgeflows-capital-conformance.yml
- group: agent
  href: https://artifacts.apis.io/surgeflows-capital/llms/surgeflows-capital-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/surgeflows-capital-llms.txt
- group: auth
  href: https://artifacts.apis.io/surgeflows-capital/well-known/surgeflows-capital-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/surgeflows-capital-security.txt
- group: agent
  href: https://artifacts.apis.io/surgeflows-capital/well-known/surgeflows-capital-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/surgeflows-capital-well-known.yml
- group: other
  href: https://artifacts.apis.io/surgeflows-capital/hosts/surgeflows-capital-hosts.yml
  title: ''
  type: Hosts
  url: hosts/surgeflows-capital-hosts.yml
- group: other
  href: https://artifacts.apis.io/surgeflows-capital/vendors/surgeflows-capital-vendors.yml
  title: ''
  type: Vendors
  url: vendors/surgeflows-capital-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://surgeflows.capital/news
- group: other
  title: ''
  type: Leadership
  url: https://surgeflows.capital/about/team
- group: auth
  href: https://artifacts.apis.io/surgeflows-capital/security/surgeflows-capital-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/surgeflows-capital-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/surgeflows-capital/security/surgeflows-capital-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/surgeflows-capital-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://surgeflows.capital
- group: docs
  title: ''
  type: Documentation
  url: https://surgeflows.capital/developers
- group: docs
  title: ''
  type: APIReference
  url: https://surgeflows.capital/developers
- group: start
  title: ''
  type: GettingStarted
  url: https://surgeflows.capital/try
- group: operate
  title: ''
  type: Support
  url: https://surgeflows.capital/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://surgeflows.capital/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://surgeflows.capital/terms
created: '2026-11-22'
description: SurgeFlow provides public stock research data across US, China, Japan, and Hong Kong markets. It offers free membership tools such as hotlists, macro model votes, sentiment picks, technical cohorts, factor portfolios, and fundamental rankings. The platform aggregates company fundamentals, ownership, news, and market data, presenting them with source dates and transparent methodology for users to explore and analyze.
image: https://surgeflows.capital/brand/surgeflow-social-card-v3.png
layout: provider
modified: '2026-11-22'
name: SurgeFlow Public Data API
nav: Providers
network: true
overview: 'SurgeFlow Public Data API publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Companies API, Meta API, Signature API, and 1 more. Tagged areas include Stock Research, Market Data, Institutional Ownership, Macro Indicators, and Factor Models.


  The SurgeFlow Public Data API catalog on APIs.io includes 1 Spectral governance ruleset.


  SurgeFlow Public Data API''s developer surface includes authentication, documentation, API reference, getting-started guide, support, and 19 more developer resources.'
random_paper: 4
rules:
- authorship: generated
  effective_rule_count: 75
  extends:
  - spectral:oas
  name: SurgeFlow Public Data API API Rules
  rule_count: 34
  severity_counts:
    error: 32
    hint: 0
    info: 1
    warn: 1
  slug: surgeflows-capital-rules
score:
  band: developing
  composite: 41.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.31
      facet: regulatory
      mean: 20.6
      score: 29.3
      weight: 0.15
    base: 40.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.38
  coverage:
    artifact_dirs: 17
    catalog_earned: 42.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.8
    contract_governance: 22.0
    contract_quality: 48.7
    developer_ergonomics: 44.2
    discoverability: 94.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 41.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Securities & Market Data
    regime_id: securities_market_data
    score: 29.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: SurgeFlow Public Data API Authentication
  slug: surgeflows-capital-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: SurgeFlow Public Data API Domain Security
  slug: surgeflows-capital-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: SurgeFlow Public Data API Vulnerability Disclosure
  slug: surgeflows-capital-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: surgeflows-capital
tags:
- Stock Research
- Market Data
- Institutional Ownership
- Macro Indicators
- Factor Models
website: https://surgeflows.capital
---
