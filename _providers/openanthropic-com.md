---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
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
    auth_clarity: bearer
    cli: three_quarters
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.7
  scored_at: '2026-12-12'
api_count: 2
apis:
- description: Anthropic large language model API
  name: Anthropic API
  slug: anthropic-api
- baseURL: https://api.anthropic.com
  baseurl_source: declared
  description: 'OpenAnthropic API as documented publicly: 132 operations. Contract generated from the documentation by API Evangelist (2026-11-20); not the provider''s own document.'
  name: OpenAnthropic API
  slug: openanthropic-com-api
artifact_total: 15
asyncapis:
- description: ''
  name: Openanthropic Com Webhooks
  slug: openanthropic-com-webhooks
common:
- group: other
  href: https://artifacts.apis.io/openanthropic-com/capabilities/openanthropic-com-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/openanthropic-com-capability-edges.yml
- group: design
  href: https://artifacts.apis.io/openanthropic-com/rules/openanthropic-com-rules.yml
  title: ''
  type: Spectral
  url: rules/openanthropic-com-rules.yml
- group: design
  href: https://artifacts.apis.io/openanthropic-com/json-ld/openanthropic-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/openanthropic-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/openanthropic-com/vocabulary/openanthropic-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/openanthropic-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/openanthropic-com/asyncapi/openanthropic-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/openanthropic-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/openanthropic-com/data-model/openanthropic-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/openanthropic-com-data-model.yml
- group: build
  href: https://artifacts.apis.io/openanthropic-com/cli/openanthropic-com-cli.yml
  title: ''
  type: CLI
  url: cli/openanthropic-com-cli.yml
- group: operate
  href: https://artifacts.apis.io/openanthropic-com/changelog/openanthropic-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/openanthropic-com-changelog.yml
- group: auth
  href: https://artifacts.apis.io/openanthropic-com/authentication/openanthropic-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/openanthropic-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/openanthropic-com/conformance/openanthropic-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/openanthropic-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/openanthropic-com/llms/openanthropic-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/openanthropic-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/openanthropic-com/well-known/openanthropic-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/openanthropic-com-security.txt
- group: agent
  href: https://artifacts.apis.io/openanthropic-com/well-known/openanthropic-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/openanthropic-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/openanthropic-com/hosts/openanthropic-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/openanthropic-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/openanthropic-com/vendors/openanthropic-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/openanthropic-com-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.anthropic.com/
- group: auth
  title: ''
  type: Security
  url: https://www.anthropic.com/news/security
- group: operate
  title: ''
  type: Roadmap
  url: https://www.anthropic.com/responsible-scaling-policy/roadmap
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.anthropic.com/legal/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://www.anthropic.com/news
- group: other
  title: ''
  type: Leadership
  url: https://www.anthropic.com/company/leadership
- group: start
  title: ''
  type: GettingStarted
  url: https://platform.claude.com/docs/en/agents-and-tools/agent-skills/quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://docs.anthropic.com/
- group: auth
  href: https://artifacts.apis.io/openanthropic-com/security/openanthropic-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/openanthropic-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/openanthropic-com/security/openanthropic-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/openanthropic-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.anthropic.com/
coverage:
  checked: '2026-11-20'
  detail: Docs site renders via JavaScript, preventing machine-readable spec discovery.
  evidence:
  - status: 200
    url: https://docs.anthropic.com
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-19'
description: OpenAnthropic is a company focused on providing advanced AI models and services. It aims to develop safe and beneficial artificial intelligence, offering APIs for developers to integrate large language models into applications. The company emphasizes research, safety, and openness in AI development, targeting a broad range of use cases from chat assistants to specialized tools.
image: https://assets.claude.com/6d4a0d28992ade92d6fa63646fd9c9d318245c6c.jpg
json_schemas:
- name: GetV1OrganizationsAnalyticsConnectorsResponse
  property_count: 17
  slug: openanthropic-com-get-v1-organizations-analytics-connectors-response
- name: GetV1OrganizationsAnalyticsSkillsResponse
  property_count: 18
  slug: openanthropic-com-get-v1-organizations-analytics-skills-response
- name: GetV1OrganizationsAnalyticsSummariesResponse
  property_count: 2
  slug: openanthropic-com-get-v1-organizations-analytics-summaries-response
- name: GetV1OrganizationsSpendLimitIncreaseRequestsResponse
  property_count: 9
  slug: openanthropic-com-get-v1-organizations-spend-limit-increase-requests-response
- name: GetV1OrganizationsSpendLimitIncreaseRequestsSpendLimitIncrea
  property_count: 9
  slug: openanthropic-com-get-v1-organizations-spend-limit-increase-requests-spend-limit-increa
- name: PostV1OrganizationsSpendLimitIncreaseRequestsSpendLimitIncre2
  property_count: 10
  slug: openanthropic-com-post-v1-organizations-spend-limit-increase-requests-spend-limit-incre2
jsonld:
- class_count: 120
  name: Openanthropic Com Context
  property_count: 137
  slug: openanthropic-com-context
layout: provider
modified: '2026-11-19'
name: OpenAnthropic
nav: Providers
network: true
overview: 'OpenAnthropic is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Machine Learning, LLM, and Safety.


  The OpenAnthropic catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  OpenAnthropic''s developer surface includes CLI, changelog, authentication, getting-started guide, documentation, and 21 more developer resources.'
random_paper: 2
rate_limits:
- limit_count: 0
  name: OpenAnthropic Rate Limits
  slug: openanthropic-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: OpenAnthropic API Rules
  rule_count: 44
  severity_counts:
    error: 40
    hint: 0
    info: 2
    warn: 2
  slug: openanthropic-com-rules
score:
  band: thin
  composite: 35.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.1
      facet: regulatory
      mean: 15.1
      score: 29.1
      weight: 0.15
    base: 33.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.94
  coverage:
    artifact_dirs: 22
    catalog_earned: 57.8
    catalog_earned_first_party: 0.0
    catalog_gap: 57.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -1.6
  facets:
    access_clarity: 14.9
    contract_governance: 22.0
    contract_quality: 36.8
    developer_ergonomics: 32.6
    discoverability: 78.6
    operational_transparency: 35.7
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 37.5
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
    score: 29.1
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: OpenAnthropic Authentication
  slug: openanthropic-com-authentication
  summary_line: 4 schemes
- kind: domain-security
  name: OpenAnthropic Domain Security
  slug: openanthropic-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: OpenAnthropic Vulnerability Disclosure
  slug: openanthropic-com-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
slug: openanthropic-com
tags:
- Company
- Artificial Intelligence
- Machine Learning
- LLM
- Safety
website: https://www.anthropic.com/
---
