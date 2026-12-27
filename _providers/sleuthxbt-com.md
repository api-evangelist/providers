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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 35.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://sleuthxbt.com
  baseurl_source: declared
  description: SleuthXBT API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-22); not the provider's own document.
  name: SleuthXBT API
  slug: sleuthxbt-com-api
artifact_total: 12
common:
- group: commercial
  href: https://artifacts.apis.io/sleuthxbt-com/plans/sleuthxbt-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sleuthxbt-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/sleuthxbt-com/rules/sleuthxbt-com-rules.yml
  title: ''
  type: Spectral
  url: rules/sleuthxbt-com-rules.yml
- group: design
  href: https://artifacts.apis.io/sleuthxbt-com/json-ld/sleuthxbt-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/sleuthxbt-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/sleuthxbt-com/vocabulary/sleuthxbt-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/sleuthxbt-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/sleuthxbt-com/data-model/sleuthxbt-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/sleuthxbt-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/sleuthxbt-com/authentication/sleuthxbt-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sleuthxbt-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/sleuthxbt-com/conformance/sleuthxbt-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sleuthxbt-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/sleuthxbt-com/llms/sleuthxbt-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sleuthxbt-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/sleuthxbt-com/well-known/sleuthxbt-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sleuthxbt-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/sleuthxbt-com/hosts/sleuthxbt-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/sleuthxbt-com-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sleuthxbt.com/terms
- group: start
  title: ''
  type: SignUp
  url: https://sleuthxbt.com/signup?cta=nav_primary
- group: start
  title: ''
  type: Sandbox
  url: https://sleuthxbt.com/dashboard/playground
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sleuthxbt.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://sleuthxbt.com/pricing
- group: start
  title: ''
  type: GettingStarted
  url: https://sleuthxbt.com/docs/quickstart
- group: docs
  title: ''
  type: APIReference
  url: https://sleuthxbt.com/docs/api
- group: auth
  href: https://artifacts.apis.io/sleuthxbt-com/security/sleuthxbt-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sleuthxbt-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sleuthxbt.com
- group: docs
  title: ''
  type: Documentation
  url: https://sleuthxbt.com/docs
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://sleuthxbt.com/api/mcp
  - status: 200
    url: https://sleuthxbt.com
  reason: partner-login
  state: gated
created: '2026-12-22'
description: SleuthXBT provides on‑chain analytics for AI agents and analysts, delivering plain‑English answers about tokens, wallets and traders. Powered by its own nodes and indexers, it covers over 13 million wallets with identity data, offering REST API, chat interface and MCP integration. The service includes free tier with five queries and supports multiple blockchain networks.
image: https://sleuthxbt.com/opengraph-image.png
json_schemas:
- name: GetApiV1AccountResponse
  property_count: 7
  slug: sleuthxbt-com-get-api-v1-account-response
- name: GetArticleResponse
  property_count: 4
  slug: sleuthxbt-com-get-article-response
- name: PostApiMcpRequest
  property_count: 4
  slug: sleuthxbt-com-post-api-mcp-request
- name: PostApiMcpResponse
  property_count: 1
  slug: sleuthxbt-com-post-api-mcp-response
- name: PostApiV1AccountRequest
  property_count: 1
  slug: sleuthxbt-com-post-api-v1-account-request
- name: PostApiV1AccountResponse
  property_count: 7
  slug: sleuthxbt-com-post-api-v1-account-response
jsonld:
- class_count: 7
  name: Sleuthxbt Com Context
  property_count: 13
  slug: sleuthxbt-com-context
layout: provider
modified: '2026-12-22'
name: SleuthXBT
nav: Providers
network: true
overview: 'SleuthXBT is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, On-Chain Analytics, AI Agents, Blockchain, and Data API.


  The SleuthXBT catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  SleuthXBT''s developer surface includes authentication, signup flow, sandbox, pricing, getting-started guide, API reference, documentation, and 13 more developer resources.'
plans:
- name: SleuthXBT Plans Pricing
  plan_count: 5
  slug: sleuthxbt-com-plans-pricing
random_paper: 39
rules:
- authorship: generated
  effective_rule_count: 81
  extends:
  - spectral:oas
  name: SleuthXBT API Rules
  rule_count: 40
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 1
  slug: sleuthxbt-com-rules
score:
  band: developing
  composite: 39.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 38.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.53
  coverage:
    artifact_dirs: 19
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 28.9
    developer_ergonomics: 46.5
    discoverability: 73.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: SleuthXBT Authentication
  slug: sleuthxbt-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: SleuthXBT Domain Security
  slug: sleuthxbt-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: sleuthxbt-com
tags:
- Company
- On-Chain Analytics
- AI Agents
- Blockchain
- Data API
website: https://sleuthxbt.com
---
