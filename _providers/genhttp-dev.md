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
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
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
  score: 16.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for managing lambdas, versions, deployments and system info.
  name: GenHTTP Lambda API
  slug: genhttp-lambda-api
- baseURL: https://genhttp.dev/api/v1
  baseurl_source: declared
  description: GenHTTP Lambda hosts small C# web applications. A **lambda** is a snippet of C#
  name: GenHTTP Lambda API V1 API
  slug: genhttp-lambda-api-v1-api
artifact_total: 11
common:
- group: design
  href: https://artifacts.apis.io/genhttp-dev/rules/genhttp-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/genhttp-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/genhttp-dev/json-ld/genhttp-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/genhttp-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/genhttp-dev/vocabulary/genhttp-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/genhttp-dev-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/genhttp-dev/data-model/genhttp-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/genhttp-dev-data-model.yml
- group: design
  href: https://artifacts.apis.io/genhttp-dev/errors/genhttp-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/genhttp-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/genhttp-dev/conformance/genhttp-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/genhttp-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/genhttp-dev/llms/genhttp-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/genhttp-dev-llms.txt
- group: agent
  href: https://artifacts.apis.io/genhttp-dev/well-known/genhttp-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/genhttp-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/genhttp-dev/hosts/genhttp-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/genhttp-dev-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://genhttp.dev/en/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://genhttp.dev/en/privacy
- group: docs
  title: ''
  type: APIReference
  url: https://genhttp.dev/llms.txt
- group: auth
  href: https://artifacts.apis.io/genhttp-dev/security/genhttp-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/genhttp-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://genhttp.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://genhttp.dev/en/docs
- group: start
  title: ''
  type: DeveloperPortal
  url: https://genhttp.dev/en
- group: start
  title: ''
  type: GettingStarted
  url: https://genhttp.dev/en/build
created: '2026-11-09'
description: GenHTTP provides an AI-powered app builder platform that creates, hosts, and shares web applications for free without sign‑up. Users describe an app, and the service generates a fully functional site with features like polls, guestbooks, leaderboards, and multiplayer games, hosted on genhttp.dev. The platform offers multilingual support, a developer portal, and open access to its Lambda runtime.
image: https://genhttp.dev/social/default.png
json_schemas:
- name: AnalyticsResponse
  property_count: 22
  slug: genhttp-dev-analytics-response
- name: DataStoreResponse
  property_count: 8
  slug: genhttp-dev-data-store-response
- name: FeatureResponse
  property_count: 16
  slug: genhttp-dev-feature-response
- name: LambdaResponse
  property_count: 17
  slug: genhttp-dev-lambda-response
- name: LambdaSummaryResponse
  property_count: 10
  slug: genhttp-dev-lambda-summary-response
- name: PlatformResponse
  property_count: 9
  slug: genhttp-dev-platform-response
jsonld:
- class_count: 118
  name: Genhttp Dev Context
  property_count: 332
  slug: genhttp-dev-context
layout: provider
modified: '2026-11-09'
name: GenHTTP
nav: Providers
network: true
overview: 'GenHTTP publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including Lambda API V1 API, and 1 more. Tagged areas include Artificial Intelligence, App Builder, Free Hosting, Multilingual, and Open Platform.


  The GenHTTP catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  GenHTTP''s developer surface includes API reference, documentation, getting-started guide, and 14 more developer resources.'
random_paper: 6
rules:
- authorship: generated
  effective_rule_count: 99
  extends:
  - spectral:oas
  name: GenHTTP API Rules
  rule_count: 58
  severity_counts:
    error: 45
    hint: 0
    info: 3
    warn: 10
  slug: genhttp-dev-rules
score:
  band: thin
  composite: 34.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.27
      facet: regulatory
      mean: 15.1
      score: 13.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 35.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 34.67
  coverage:
    artifact_dirs: 19
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 35.6
    contract_quality: 60.3
    developer_ergonomics: 27.9
    discoverability: 73.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 34.7
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/genhttp-dev/genhttp-dev-2026-12-08T211650.png
security:
- kind: domain-security
  name: GenHTTP Domain Security
  slug: genhttp-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: genhttp-dev
tags:
- Artificial Intelligence
- App Builder
- Free Hosting
- Multilingual
- Open Platform
website: https://genhttp.dev/
---
