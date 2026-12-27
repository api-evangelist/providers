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
    dynamic_client_registration: false
    error_semantics: derived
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 23.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Sovrnti Agentic Access
  operation_count: 11
  slug: sovrnti-io-agentic-access
  summary_line: 11 operations · 1 acting
api_count: 1
apis:
- baseURL: https://graph.sovrnti.io
  baseurl_source: declared
  description: The Builders API from Sovrnti — 2 operation(s) for builders.
  name: Sovrnti Builders API
  slug: sovrnti-io-builders-api
- baseURL: https://graph.sovrnti.io
  baseurl_source: declared
  description: The Geographies API from Sovrnti — 1 operation(s) for geographies.
  name: Sovrnti Geographies API
  slug: sovrnti-io-geographies-api
- baseURL: https://graph.sovrnti.io
  baseurl_source: declared
  description: The Markets API from Sovrnti — 6 operation(s) for markets.
  name: Sovrnti Markets API
  slug: sovrnti-io-markets-api
- baseURL: https://graph.sovrnti.io
  baseurl_source: declared
  description: The Products API from Sovrnti — 1 operation(s) for products.
  name: Sovrnti Products API
  slug: sovrnti-io-products-api
artifact_total: 8
common:
- group: agent
  href: https://artifacts.apis.io/sovrnti-io/agentic-access/sovrnti-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/sovrnti-io-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/sovrnti-io/rules/sovrnti-io-rules.yml
  title: ''
  type: Spectral
  url: rules/sovrnti-io-rules.yml
- group: design
  href: https://artifacts.apis.io/sovrnti-io/vocabulary/sovrnti-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/sovrnti-io-vocabulary.yml
- group: operate
  href: https://artifacts.apis.io/sovrnti-io/changelog/sovrnti-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/sovrnti-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/sovrnti-io/errors/sovrnti-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/sovrnti-io-problem-types.yml
- group: design
  href: https://artifacts.apis.io/sovrnti-io/conformance/sovrnti-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sovrnti-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/sovrnti-io/llms/sovrnti-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sovrnti-io-llms.txt
- group: other
  href: https://artifacts.apis.io/sovrnti-io/a2a/sovrnti-io-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/sovrnti-io-a2a.yml
- group: other
  href: https://artifacts.apis.io/sovrnti-io/hosts/sovrnti-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sovrnti-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/sovrnti-io/vendors/sovrnti-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sovrnti-io-vendors.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.sovrnti.io/resources/changelog/launched
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.sovrnti.io/mcp/quickstart
- group: docs
  title: ''
  type: APIReference
  url: https://docs.sovrnti.io/llms.txt
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/sovrnti
- group: auth
  href: https://artifacts.apis.io/sovrnti-io/authentication/sovrnti-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sovrnti-io-authentication.yml
- group: auth
  href: https://artifacts.apis.io/sovrnti-io/security/sovrnti-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sovrnti-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sovrnti.io/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.sovrnti.io
- group: company
  title: ''
  type: Blog
  url: https://sovrnti.io/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://sovrnti.io/pricing
- group: start
  title: ''
  type: Login
  url: https://app.sovrnti.io/signup
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sovrnti.io/legal/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sovrnti.io/legal/terms
created: '2026-11-25'
description: Sovrnti provides sovereign technology benchmarking, offering a platform that helps organizations compare and evaluate tech products across innovation, control, and scale. The site features benchmark data, pricing, documentation, and a decision‑support tool called Sherpa that integrates with existing AI tools. Sovrnti aims to simplify technology decisions by delivering evidence‑based scores and detailed analyses for various market segments.
layout: provider
modified: '2026-11-25'
name: Sovrnti
nav: Providers
network: true
overview: 'Sovrnti publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Builders API, Geographies API, Markets API, and 1 more. Tagged areas include Sovereign, Benchmarking, Artificial Intelligence, Decision Support, and Technology.


  The Sovrnti catalog on APIs.io includes 1 Spectral governance ruleset.


  Sovrnti''s developer surface includes changelog, getting-started guide, API reference, authentication, documentation, engineering blog, pricing, and 16 more developer resources.'
random_paper: 10
rules:
- authorship: generated
  effective_rule_count: 90
  extends:
  - spectral:oas
  name: Sovrnti API Rules
  rule_count: 49
  severity_counts:
    error: 46
    hint: 0
    info: 2
    warn: 1
  slug: sovrnti-io-rules
score:
  band: developing
  composite: 41.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.66
      facet: regulatory
      mean: 15.1
      score: 19.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 41.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.59
  coverage:
    artifact_dirs: 21
    catalog_earned: 40.8
    catalog_earned_first_party: 0.0
    catalog_gap: 74.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 22.0
    contract_quality: 55.8
    developer_ergonomics: 41.9
    discoverability: 69.6
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 41.6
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
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Sovrnti Authentication
  slug: sovrnti-io-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Sovrnti Domain Security
  slug: sovrnti-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: sovrnti-io
tags:
- Sovereign
- Benchmarking
- Artificial Intelligence
- Decision Support
- Technology
website: https://sovrnti.io/
---
