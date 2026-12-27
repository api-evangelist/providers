---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: three_quarters
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 41.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Web analytics platform with an HTTP API that AI agents can query.
  name: Agent Analytics API
  slug: agent-analytics-api
- baseURL: https://api.agentanalytics.sh
  baseurl_source: declared
  conformant_ops: 1
  description: Web analytics platform with an HTTP API that AI agents can query.
  name: Agent Analytics API API
  slug: agent-analytics-api-api
artifact_total: 14
common:
- group: design
  href: https://artifacts.apis.io/agentanalytics-sh/rules/agentanalytics-sh-rules.yml
  title: ''
  type: Spectral
  url: rules/agentanalytics-sh-rules.yml
- group: design
  href: https://artifacts.apis.io/agentanalytics-sh/json-ld/agentanalytics-sh-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/agentanalytics-sh-context.jsonld
- group: design
  href: https://artifacts.apis.io/agentanalytics-sh/vocabulary/agentanalytics-sh-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/agentanalytics-sh-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/agentanalytics-sh/conformance/agentanalytics-sh-conformance.yml
  title: ''
  type: Conformance
  url: conformance/agentanalytics-sh-conformance.yml
- group: operate
  href: https://artifacts.apis.io/agentanalytics-sh/rate-limits/agentanalytics-sh-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/agentanalytics-sh-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/agentanalytics-sh/data-model/agentanalytics-sh-data-model.yml
  title: ''
  type: DataModel
  url: data-model/agentanalytics-sh-data-model.yml
- group: build
  href: https://artifacts.apis.io/agentanalytics-sh/cli/agentanalytics-sh-cli.yml
  title: ''
  type: CLI
  url: cli/agentanalytics-sh-cli.yml
- group: auth
  href: https://artifacts.apis.io/agentanalytics-sh/security/agentanalytics-sh-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/agentanalytics-sh-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/agentanalytics-sh/authentication/agentanalytics-sh-authentication.yml
  title: ''
  type: Authentication
  url: authentication/agentanalytics-sh-authentication.yml
- group: design
  href: https://artifacts.apis.io/agentanalytics-sh/errors/agentanalytics-sh-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/agentanalytics-sh-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/agentanalytics-sh/llms/agentanalytics-sh-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/agentanalytics-sh-llms.txt
- group: auth
  href: https://artifacts.apis.io/agentanalytics-sh/well-known/agentanalytics-sh-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/agentanalytics-sh-security.txt
- group: agent
  href: https://artifacts.apis.io/agentanalytics-sh/well-known/agentanalytics-sh-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/agentanalytics-sh-well-known.yml
- group: other
  href: https://artifacts.apis.io/agentanalytics-sh/hosts/agentanalytics-sh-hosts.yml
  title: ''
  type: Hosts
  url: hosts/agentanalytics-sh-hosts.yml
- group: other
  href: https://artifacts.apis.io/agentanalytics-sh/vendors/agentanalytics-sh-vendors.yml
  title: ''
  type: Vendors
  url: vendors/agentanalytics-sh-vendors.yml
- group: build
  href: https://artifacts.apis.io/agentanalytics-sh/packages/agentanalytics-sh-packages.yml
  title: ''
  type: SDKs
  url: packages/agentanalytics-sh-packages.yml
- group: build
  href: https://artifacts.apis.io/agentanalytics-sh/packages/agentanalytics-sh-packages.yml
  title: ''
  type: Packages
  url: packages/agentanalytics-sh-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://agentanalytics.sh/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://agentanalytics.sh/privacy/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.agentanalytics.sh/getting-started/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.agentanalytics.sh`
- group: docs
  title: ''
  type: APIReference
  url: https://docs.agentanalytics.sh/llms.txt
- group: auth
  href: https://artifacts.apis.io/agentanalytics-sh/security/agentanalytics-sh-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/agentanalytics-sh-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/agentanalytics-sh/security/agentanalytics-sh-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/agentanalytics-sh-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://agentanalytics.sh/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.agentanalytics.sh/
- group: commercial
  title: ''
  type: Pricing
  url: https://agentanalytics.sh/pricing/
- group: company
  title: ''
  type: Blog
  url: https://blog.agentanalytics.sh/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Agent-Analytics
- group: operate
  title: ''
  type: Support
  url: https://agentanalytics.sh/contact/
- group: commercial
  href: https://artifacts.apis.io/agentanalytics-sh/terms/agentanalytics-sh-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/agentanalytics-sh-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/agentanalytics-sh/privacy/agentanalytics-sh-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/agentanalytics-sh-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/agentanalytics-sh/eligibility/agentanalytics-sh-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/agentanalytics-sh-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/agentanalytics-sh/data-license/agentanalytics-sh-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/agentanalytics-sh-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/agent-analytics/skills
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/agent-analytics/agent-analytics-plugin
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://agentanalytics.sh/.well-known/agent-skills/index.json
created: '2026-10-31'
description: Agent Analytics provides AI‑agent‑ready web analytics, offering real‑time product evidence such as traffic, events, funnels, retention, and experiment results. Their platform includes a hosted MCP, a CLI, and a skill that lets agents like Claude, Cursor, and ChatGPT query analytics data. Users can start for free, integrate via SDKs, and view dashboards. The service emphasizes open‑source MIT licensing and supports multiple languages and frameworks.
image: https://agentanalytics.sh/assets/og-logo.png
json_schemas:
- name: FunnelRequest
  property_count: 7
  slug: agentanalytics-sh-funnel-request
- name: FunnelResponse
  property_count: 4
  slug: agentanalytics-sh-funnel-response
- name: PaymentHandoff
  property_count: 11
  slug: agentanalytics-sh-payment-handoff
- name: QueryRequest
  property_count: 11
  slug: agentanalytics-sh-query-request
- name: StatsResponse
  property_count: 8
  slug: agentanalytics-sh-stats-response
- name: TrackRequest
  property_count: 6
  slug: agentanalytics-sh-track-request
jsonld:
- class_count: 73
  name: Agentanalytics Sh Context
  property_count: 228
  slug: agentanalytics-sh-context
layout: provider
modified: '2026-10-31'
name: Agent Analytics
nav: Providers
network: true
overview: 'Agent Analytics publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including API API, and 1 more. Tagged areas include Analytics, Artificial Intelligence, Web Analytics, Open Source, and Software-as-a-Service.


  The Agent Analytics catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Agent Analytics'' developer surface includes CLI, authentication, getting-started guide, API reference, documentation, pricing, engineering blog, and 30 more developer resources.'
random_paper: 39
rate_limits:
- limit_count: 5
  name: Agent Analytics Rate Limits
  slug: agentanalytics-sh-rate-limits
rules:
- authorship: generated
  effective_rule_count: 57
  extends:
  - spectral:oas
  name: Agent Analytics API Rules
  rule_count: 16
  severity_counts:
    error: 10
    hint: 0
    info: 3
    warn: 3
  slug: agentanalytics-sh-rules
score:
  band: developing
  composite: 54.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.06
      facet: regulatory
      mean: 15.1
      score: 28.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 54.19
  coverage:
    artifact_dirs: 29
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 38.3
    contract_governance: 22.0
    contract_quality: 59.6
    developer_ergonomics: 73.7
    discoverability: 73.2
    operational_transparency: 42.9
  previous_composite: 54.2
  provenance:
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/agentanalytics-sh/agentanalytics-sh-2026-12-08T091549.png
security:
- kind: authentication
  name: Agent Analytics Authentication
  slug: agentanalytics-sh-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: Agent Analytics Domain Security
  slug: agentanalytics-sh-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Agent Analytics Vulnerability Disclosure
  slug: agentanalytics-sh-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: agentanalytics-sh
tags:
- Analytics
- Artificial Intelligence
- Web Analytics
- Open Source
- Software-as-a-Service
website: https://agentanalytics.sh/
---
