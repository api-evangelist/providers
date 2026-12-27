---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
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
    openapi_examples: verified
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 36.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Design Arena Agentic Access
  operation_count: 3
  slug: design-arena-agentic-access
  summary_line: 3 operations
api_count: 1
apis:
- baseURL: https://www.designarena.ai/api/v1
  baseurl_source: declared
  description: Discover available arenas and categories
  name: Design Arena Discovery API
  slug: design-arena-discovery-api
- baseURL: https://www.designarena.ai/api/v1
  baseurl_source: declared
  description: Access leaderboard rankings for AI models across different arenas
  name: Design Arena Leaderboard API
  slug: design-arena-leaderboard-api
- baseURL: https://www.designarena.ai/api/v1
  baseurl_source: declared
  description: Aggregate model data across all arenas
  name: Design Arena Models API
  slug: design-arena-models-api
artifact_total: 17
common:
- group: agent
  href: https://artifacts.apis.io/design-arena/agentic-access/design-arena-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/design-arena-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/design-arena/plans/design-arena-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/design-arena-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/design-arena/rules/design-arena-rules.yml
  title: ''
  type: Spectral
  url: rules/design-arena-rules.yml
- group: design
  href: https://artifacts.apis.io/design-arena/json-ld/design-arena-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/design-arena-context.jsonld
- group: design
  href: https://artifacts.apis.io/design-arena/vocabulary/design-arena-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/design-arena-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/design-arena/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/design-arena/data-model/design-arena-data-model.yml
  title: ''
  type: DataModel
  url: data-model/design-arena-data-model.yml
- group: operate
  href: https://artifacts.apis.io/design-arena/changelog/design-arena-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/design-arena-changelog.yml
- group: design
  href: https://artifacts.apis.io/design-arena/conventions/design-arena-conventions.yml
  title: ''
  type: Conventions
  url: conventions/design-arena-conventions.yml
- group: auth
  title: ''
  type: Compliance
  url: https://intelligence.ai/security
- group: operate
  href: https://artifacts.apis.io/design-arena/lifecycle/design-arena-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/design-arena-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/design-arena/lifecycle/design-arena-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/design-arena-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/design-arena/errors/design-arena-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/design-arena-error-codes.yml
- group: design
  href: https://artifacts.apis.io/design-arena/errors/design-arena-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/design-arena-problem-types.yml
- group: design
  href: https://artifacts.apis.io/design-arena/conformance/design-arena-conformance.yml
  title: ''
  type: Conformance
  url: conformance/design-arena-conformance.yml
- group: other
  href: https://artifacts.apis.io/design-arena/overlays/design-arena-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/design-arena-openapi-overlay.yaml
- group: other
  href: https://artifacts.apis.io/design-arena/a2a/design-arena-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/design-arena-a2a.yml
- group: agent
  href: https://artifacts.apis.io/design-arena/well-known/design-arena-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/design-arena-well-known.yml
- group: other
  href: https://artifacts.apis.io/design-arena/hosts/design-arena-hosts.yml
  title: ''
  type: Hosts
  url: hosts/design-arena-hosts.yml
- group: build
  href: https://artifacts.apis.io/design-arena/integrations/design-arena-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/design-arena-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/design-arena/vendors/design-arena-vendors.yml
  title: ''
  type: Vendors
  url: vendors/design-arena-vendors.yml
- group: auth
  href: https://artifacts.apis.io/design-arena/authentication/design-arena-authentication.yml
  title: ''
  type: Authentication
  url: authentication/design-arena-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://intelligence.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.designarena.ai/introduction
- group: docs
  title: ''
  type: APIReference
  url: https://docs.designarena.ai/api-reference/overview
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.designarena.ai/quickstart
- group: start
  title: ''
  type: DeveloperPortal
  url: https://intelligence.ai/developers/apply
- group: start
  title: ''
  type: Login
  url: https://console.designarena.ai/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.designarena.ai/
- group: company
  title: ''
  type: Blog
  url: https://intelligence.ai/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://intelligence.ai/changelog
- group: operate
  title: ''
  type: Support
  url: https://intelligence.ai/contact
- group: auth
  title: ''
  type: Security
  url: https://intelligence.ai/security
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Design-Arena
- group: commercial
  title: ''
  type: TermsOfService
  url: https://intelligence.ai/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://intelligence.ai/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/design-arena-ai
- group: other
  title: ''
  type: X
  url: https://x.com/designarena
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@intelligence_ai
- group: auth
  href: https://artifacts.apis.io/design-arena/security/design-arena-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/design-arena-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/design-arena/security/design-arena-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/design-arena-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/design-arena/security/design-arena-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/design-arena-domain-security.yml
created: '2026-12-15'
description: 'Design Arena is a crowdsourced benchmarking platform for generative AI, backed by Y Combinator, that runs continuous ELO-based tournaments in which people vote on outputs from competing models across categories such as websites, games, images, video, audio, 3D and agentic app building. DesignArena has since expanded into Intelligence (intelligence.ai, footer: "Intelligence, creators of DesignArena"), and designarena.ai now redirects there. Its Design Arena API gives approved developers key-based, real-time access to leaderboard data for the Models, Builders and Agents arenas.'
image: https://intelligence.ai/api/og
json_schemas:
- name: ArenasResponse
  property_count: 3
  slug: design-arena-arenas-response
- name: LeaderboardResponse
  property_count: 4
  slug: design-arena-leaderboard-response
- name: ModelsResponse
  property_count: 4
  slug: design-arena-models-response
jsonld:
- class_count: 10
  name: Design Arena Context
  property_count: 26
  slug: design-arena-context
layout: provider
modified: '2026-12-15'
name: Design Arena
nav: Providers
network: true
overview: 'Design Arena publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Discovery API, Leaderboard API, and Models API. Tagged areas include Company, Artificial Intelligence, Generative AI, Benchmarking, and Leaderboards.


  The Design Arena catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Design Arena''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, engineering blog, support, and 35 more developer resources.'
plans:
- name: Design Arena Plans Pricing
  plan_count: 1
  slug: design-arena-plans-pricing
random_paper: 38
rate_limits:
- limit_count: 0
  name: Design Arena Rate Limits
  slug: design-arena-rate-limits
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: Design Arena API Rules
  rule_count: 55
  severity_counts:
    error: 53
    hint: 0
    info: 1
    warn: 1
  slug: design-arena-rules
score:
  band: strong
  composite: 61.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.75
      facet: regulatory
      mean: 17.9
      score: 36.2
      weight: 0.15
    base: 58.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 61.02
  coverage:
    artifact_dirs: 28
    catalog_earned: 67.2
    catalog_earned_first_party: 8.0
    catalog_gap: 47.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 5.7
  facets:
    access_clarity: 57.4
    contract_governance: 22.0
    contract_quality: 78.1
    developer_ergonomics: 57.6
    discoverability: 66.1
    operational_transparency: 50.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 55.3
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 3
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 36.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: Design Arena Authentication
  slug: design-arena-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Design Arena Domain Security
  slug: design-arena-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Design Arena Vulnerability Disclosure
  slug: design-arena-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Design Arena Trust Center
  slug: design-arena-trust-center
  summary_line: SOC 2, ISO 27001
skill_count: 2
skills:
- name: design-arena-compare-models
  slug: design-arena-compare-models
  url: https://artifacts.apis.io/design-arena/skills/design-arena-compare-models.md
- name: design-arena-get-leaderboard
  slug: design-arena-get-leaderboard
  url: https://artifacts.apis.io/design-arena/skills/design-arena-get-leaderboard.md
slug: design-arena
tags:
- Company
- Artificial Intelligence
- Generative AI
- Benchmarking
- Leaderboards
- Model Evaluation
- Crowdsourcing
website: https://intelligence.ai/
---
