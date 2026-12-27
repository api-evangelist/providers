---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: flavored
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 21.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: True Value Rankings API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-27); not the provider's own document.
  name: True Value Rankings API
  slug: truevaluerankings-com-api
artifact_total: 10
common:
- group: other
  href: https://artifacts.apis.io/truevaluerankings-com/capabilities/truevaluerankings-com-capability-edges.yml
  title: True Value Rankings Business Capability Map
  type: CapabilityMap
  url: capabilities/truevaluerankings-com-capability-edges.yml
- group: operate
  href: https://artifacts.apis.io/truevaluerankings-com/rate-limits/truevaluerankings-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/truevaluerankings-com-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/truevaluerankings-com/rules/truevaluerankings-com-rules.yml
  title: ''
  type: Spectral
  url: rules/truevaluerankings-com-rules.yml
- group: design
  href: https://artifacts.apis.io/truevaluerankings-com/json-ld/truevaluerankings-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/truevaluerankings-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/truevaluerankings-com/vocabulary/truevaluerankings-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/truevaluerankings-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/truevaluerankings-com/data-model/truevaluerankings-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/truevaluerankings-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/truevaluerankings-com/security/truevaluerankings-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/truevaluerankings-com-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/truevaluerankings-com/conformance/truevaluerankings-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/truevaluerankings-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/truevaluerankings-com/llms/truevaluerankings-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/truevaluerankings-com-llms.txt
- group: other
  href: https://artifacts.apis.io/truevaluerankings-com/a2a/truevaluerankings-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/truevaluerankings-com-a2a.yml
- group: auth
  href: https://artifacts.apis.io/truevaluerankings-com/well-known/truevaluerankings-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/truevaluerankings-com-security.txt
- group: agent
  href: https://artifacts.apis.io/truevaluerankings-com/well-known/truevaluerankings-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/truevaluerankings-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/truevaluerankings-com/hosts/truevaluerankings-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/truevaluerankings-com-hosts.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://truevaluerankings.com/methodology/privacy-fungibility.html
- group: docs
  title: ''
  type: APIReference
  url: https://truevaluerankings.com/developers.html
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/TrueValueRankings
- group: auth
  href: https://artifacts.apis.io/truevaluerankings-com/security/truevaluerankings-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/truevaluerankings-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/truevaluerankings-com/security/truevaluerankings-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/truevaluerankings-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://truevaluerankings.com/
created: '2026-11-27'
description: True Value Rankings (TVR) is a cryptocurrency education and analysis platform that provides rankings, portfolio tools, and a research journal to help individual investors, institutions, and governments evaluate crypto projects based on fundamental metrics such as economic model, security, adoption, privacy, liquidity, and regulatory environment. The service offers free and premium access, allowing users to customize metric weights and compare holdings without offering price predictions or financial advice.
image: https://truevaluerankings.com/images/og-default.png
json_schemas:
- name: GetApiPricesResponse
  property_count: 5
  slug: truevaluerankings-com-get-api-prices-response
- name: PostPremiumCustomRankingRequest
  property_count: 2
  slug: truevaluerankings-com-post-premium-custom-ranking-request
- name: PostPremiumPortfolioAnalysisRequest
  property_count: 1
  slug: truevaluerankings-com-post-premium-portfolio-analysis-request
- name: PostPremiumScoreHistoryRequest
  property_count: 2
  slug: truevaluerankings-com-post-premium-score-history-request
jsonld:
- class_count: 4
  name: Truevaluerankings Com Context
  property_count: 10
  slug: truevaluerankings-com-context
layout: provider
modified: '2026-11-27'
name: True Value Rankings
nav: Providers
network: true
overview: 'True Value Rankings is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Cryptocurrency, Education, Analysis, Rankings, and Portfolio.


  The True Value Rankings catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  True Value Rankings'' developer surface includes API reference and 18 more developer resources.'
random_paper: 14
rate_limits:
- limit_count: 4
  name: True Value Rankings Rate Limits
  slug: truevaluerankings-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 77
  extends:
  - spectral:oas
  name: True Value Rankings API Rules
  rule_count: 36
  severity_counts:
    error: 34
    hint: 0
    info: 1
    warn: 1
  slug: truevaluerankings-com-rules
score:
  band: emerging
  composite: 25.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.66
      facet: regulatory
      mean: 18.4
      score: 22.8
      weight: 0.15
    base: 24.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.3
  coverage:
    artifact_dirs: 19
    catalog_earned: 66.8
    catalog_earned_first_party: 12.0
    catalog_gap: 48.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 22.0
    contract_quality: 23.3
    developer_ergonomics: 7.0
    discoverability: 75.0
    operational_transparency: 42.9
  previous_composite: 25.3
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 22.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: True Value Rankings Domain Security
  slug: truevaluerankings-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: True Value Rankings Vulnerability Disclosure
  slug: truevaluerankings-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: truevaluerankings-com
tags:
- Cryptocurrency
- Education
- Analysis
- Rankings
- Portfolio
- Research
website: https://truevaluerankings.com/
---
