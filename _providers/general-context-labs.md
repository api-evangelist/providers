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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: full
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://generalcontextlabs.com/api/platform-collect
  baseurl_source: declared
  description: Ingest API of the General Context platform, which turns an AI agent's production conversations into RL and eval tasks and a benchmark. The docs document an OTLP/HTTP traces endpoint (/api/platform-col
  name: General Context Platform Collect API
  slug: general-context-platform-collect
artifact_total: 10
common:
- group: operate
  href: https://artifacts.apis.io/general-context-labs/rate-limits/general-context-labs-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/general-context-labs-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/general-context-labs/rules/general-context-labs-rules.yml
  title: ''
  type: Spectral
  url: rules/general-context-labs-rules.yml
- group: design
  href: https://artifacts.apis.io/general-context-labs/json-ld/general-context-labs-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/general-context-labs-context.jsonld
- group: design
  href: https://artifacts.apis.io/general-context-labs/vocabulary/general-context-labs-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/general-context-labs-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/general-context-labs/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/general-context-labs/data-model/general-context-labs-data-model.yml
  title: ''
  type: DataModel
  url: data-model/general-context-labs-data-model.yml
- group: build
  href: https://artifacts.apis.io/general-context-labs/cli/general-context-labs-cli.yml
  title: ''
  type: CLI
  url: cli/general-context-labs-cli.yml
- group: operate
  href: https://artifacts.apis.io/general-context-labs/changelog/general-context-labs-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/general-context-labs-changelog.yml
- group: design
  href: https://artifacts.apis.io/general-context-labs/conventions/general-context-labs-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/general-context-labs-conventions.yml
- group: design
  href: https://artifacts.apis.io/general-context-labs/conventions/general-context-labs-conventions.yml
  title: ''
  type: Conventions
  url: conventions/general-context-labs-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://github.com/GeneralContext/sdk/blob/main/SECURITY.md
- group: auth
  href: https://artifacts.apis.io/general-context-labs/security/general-context-labs-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/general-context-labs-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/general-context-labs/authentication/general-context-labs-authentication.yml
  title: ''
  type: Authentication
  url: authentication/general-context-labs-authentication.yml
- group: design
  href: https://artifacts.apis.io/general-context-labs/lifecycle/general-context-labs-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/general-context-labs-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/general-context-labs/conformance/general-context-labs-conformance.yml
  title: ''
  type: Conformance
  url: conformance/general-context-labs-conformance.yml
- group: other
  href: https://artifacts.apis.io/general-context-labs/overlays/general-context-labs-platform-collect-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/general-context-labs-platform-collect-overlay.yaml
- group: other
  href: https://artifacts.apis.io/general-context-labs/hosts/general-context-labs-hosts.yml
  title: ''
  type: Hosts
  url: hosts/general-context-labs-hosts.yml
- group: build
  href: https://artifacts.apis.io/general-context-labs/integrations/general-context-labs-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/general-context-labs-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/general-context-labs/vendors/general-context-labs-vendors.yml
  title: ''
  type: Vendors
  url: vendors/general-context-labs-vendors.yml
- group: build
  href: https://artifacts.apis.io/general-context-labs/packages/general-context-labs-packages.yml
  title: ''
  type: SDKs
  url: packages/general-context-labs-packages.yml
- group: build
  href: https://artifacts.apis.io/general-context-labs/packages/general-context-labs-packages.yml
  title: ''
  type: Packages
  url: packages/general-context-labs-packages.yml
- group: auth
  href: https://artifacts.apis.io/general-context-labs/security/general-context-labs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/general-context-labs-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://generalcontextlabs.com
- group: start
  title: ''
  type: Login
  url: https://generalcontextlabs.com/portal
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://generalcontextlabs.com/privacy
- group: operate
  title: ''
  type: Support
  url: mailto:research@generalcontextlabs.com
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/generalcontextlabs/
- group: company
  title: ''
  type: Twitter
  url: https://x.com/generalctx
created: '2026-12-16'
description: General Context Labs builds datasets, evaluations, and products for frontier AI, working with frontier AI labs and agent companies to benchmark model capabilities and uncover failure modes. Its published work includes LongHorizonSWE, a set of multi-hour software engineering tasks with a public Pass@1 leaderboard, and 3JSBench, a benchmark of frontier models on 3D generation. Clients receive datasets, evaluations and project deliveries through a gated client portal; the company publishes no public developer API. Backed by Y Combinator.
image: https://generalcontextlabs.com/favicon.svg
json_schemas:
- name: PostApiPlatformCollectEventsRequest
  property_count: 1
  slug: general-context-labs-post-api-platform-collect-events-request
jsonld:
- class_count: 1
  name: General Labs Context
  property_count: 1
  slug: general-context-labs-context
layout: provider
modified: '2026-12-16'
name: General Context Labs
nav: Providers
network: true
overview: 'General Context Labs is listed with 1 API on the [APIs.io](https://apis.io/) network: General Context Platform Collect API. Tagged areas include Company, Artificial Intelligence, AI Evaluation, Benchmarks, and Datasets.


  The General Context Labs catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  General Context Labs'' developer surface includes CLI, changelog, authentication, support, and 24 more developer resources.'
plans:
- name: General Context Labs Plans Pricing
  plan_count: 0
  slug: general-context-labs-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 1
  name: General Context Labs Rate Limits
  slug: general-context-labs-rate-limits
rules:
- authorship: generated
  effective_rule_count: 77
  extends:
  - spectral:oas
  name: General Context Labs API Rules
  rule_count: 36
  severity_counts:
    error: 34
    hint: 0
    info: 1
    warn: 1
  slug: general-context-labs-rules
score:
  band: thin
  composite: 37.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.62
      facet: regulatory
      mean: 15.1
      score: 25.9
      weight: 0.15
    base: 36.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.67
  coverage:
    artifact_dirs: 25
    catalog_earned: 61.2
    catalog_earned_first_party: 8.0
    catalog_gap: 53.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -10.6
  facets:
    access_clarity: 19.1
    contract_governance: 35.6
    contract_quality: 21.2
    developer_ergonomics: 48.8
    discoverability: 73.2
    operational_transparency: 42.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 48.3
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: falling
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: General Context Labs Authentication
  slug: general-context-labs-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: General Context Labs Domain Security
  slug: general-context-labs-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: General Context Labs Vulnerability Disclosure
  slug: general-context-labs-vulnerability-disclosure
  summary_line: contact published
skill_count: 1
skills:
- name: report-conversation-events
  slug: general-context-labs-report-conversation-events
  url: https://artifacts.apis.io/general-context-labs/skills/general-context-labs-report-conversation-events.md
slug: general-context-labs
tags:
- Company
- Artificial Intelligence
- AI Evaluation
- Benchmarks
- Datasets
- Machine Learning
- Y Combinator
website: https://generalcontextlabs.com
---
