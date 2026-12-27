---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - rate-limits
  - security
  - sandbox
  - '{''url'': ''https://www.knewton.com/'', ''status'': 302, ''note'': ''declared website redirects to https://www.wiley.com/en-us/grow/teach-learn/teacher-resources/courseware/knewton-alta/ — a different registrable domain (knewton.com -> wiley.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 8.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'The Knewton Enterprise Platform REST API (v0) that partner learning applications integrate with to deliver continuously adaptive learning. Partners create anonymized user accounts, establish learning '
  name: Knewton Enterprise Platform API
  slug: enterprise-platform
artifact_total: 7
common:
- group: company
  title: ''
  type: Website
  url: https://www.knewton.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://dev.knewton.com/
- group: docs
  title: ''
  type: Documentation
  url: https://dev.knewton.com/
- group: docs
  title: ''
  type: APIReference
  url: https://dev.knewton.com/reference/
- group: start
  title: ''
  type: GettingStarted
  url: https://dev.knewton.com/implementation/getting-started/
- group: operate
  title: ''
  type: Support
  url: https://support.knewton.com/s/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.knewton.com/
- group: operate
  title: ''
  type: Deprecation
  url: https://dev.knewton.com/implementation/api-versioning/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.wiley.com/en-us/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.wiley.com/en-us/legal/privacy
- group: auth
  href: https://artifacts.apis.io/knewton/authentication/knewton-authentication.yml
  title: ''
  type: Authentication
  url: authentication/knewton-authentication.yml
- group: auth
  href: https://artifacts.apis.io/knewton/scopes/knewton-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/knewton-scopes.yml
- group: operate
  href: https://artifacts.apis.io/knewton/rate-limits/knewton-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/knewton-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/knewton/errors/knewton-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/knewton-problem-types.yml
- group: design
  href: https://artifacts.apis.io/knewton/conventions/knewton-conventions.yml
  title: ''
  type: Conventions
  url: conventions/knewton-conventions.yml
- group: design
  href: https://artifacts.apis.io/knewton/lifecycle/knewton-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/knewton-lifecycle.yml
- group: start
  href: https://artifacts.apis.io/knewton/sandbox/knewton-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/knewton-sandbox.yml
- group: design
  href: https://artifacts.apis.io/knewton/data-model/knewton-data-model.yml
  title: ''
  type: DataModel
  url: data-model/knewton-data-model.yml
- group: design
  href: https://artifacts.apis.io/knewton/conformance/knewton-conformance.yml
  title: ''
  type: Conformance
  url: conformance/knewton-conformance.yml
- group: build
  href: https://artifacts.apis.io/knewton/packages/knewton-packages.yml
  title: ''
  type: Packages
  url: packages/knewton-packages.yml
- group: agent
  href: https://artifacts.apis.io/knewton/well-known/knewton-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/knewton-well-known.yml
- group: agent
  href: https://artifacts.apis.io/knewton/mcp/knewton-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/knewton-mcp.yml
- group: agent
  href: https://artifacts.apis.io/knewton/llms/knewton-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/knewton-llms.txt
- group: agent
  href: https://artifacts.apis.io/knewton/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: auth
  href: https://artifacts.apis.io/knewton/security/knewton-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/knewton-domain-security.yml
- group: operate
  href: https://artifacts.apis.io/knewton/deprecation/knewton-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/knewton-deprecation-policy.yml
created: '2026-07-17'
description: Knewton is an adaptive learning technology company founded in 2008 in New York City and acquired by John Wiley & Sons in 2019, where it now ships as the Knewton alta courseware line. Its developer-facing product is the Knewton Enterprise Platform API, documented at dev.knewton.com, which lets partner learning applications send learner interaction and performance data to Knewton and receive continuously personalized content recommendations and predictive analytics in return. The platform maps the pedagogical relationships between concepts in a partner catalog into a knowledge graph, then uses it to recommend modules, track goal status and progress, and generate predicted scores. The REST API is versioned at v0, uses OAuth 2.0 client-credentials tokens, and exposes accounts, learning instances, registrations, scoped goals, graded and ungraded student events, recommendations, status-and-progress metrics, and predicted score.
image: https://dev.knewton.com/knewton-theme/assets/images/layout/logo-kw.svg
layout: provider
modified: '2026-07-19'
name: Knewton
nav: Providers
network: true
overview: 'Knewton is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Consumer, Education, EdTech, and Adaptive Learning.


  Knewton''s developer surface includes documentation, API reference, getting-started guide, support, authentication, sandbox, and 20 more developer resources.'
random_paper: 14
rate_limits:
- limit_count: 0
  name: Knewton Rate Limits
  slug: knewton-rate-limits
scopes:
- name: Knewton Scopes
  scope_count: 0
  slug: knewton-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: thin
  composite: 26.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.14
      facet: regulatory
      mean: 18.4
      score: 26.0
      weight: 0.15
    base: 25.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.63
  coverage:
    artifact_dirs: 18
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 54.1
    discoverability: 73.2
    operational_transparency: 26.2
  previous_composite: 26.6
  provenance:
    conformance: derived
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 26.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/knewton/knewton-2026-07-25T223953.png
security:
- kind: authentication
  name: Knewton Authentication
  slug: knewton-authentication
  summary_line: oauth2/http · 2 schemes
- kind: domain-security
  name: Knewton Domain Security
  slug: knewton-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 2
skills:
- name: Onboard a learner and get an adaptive recommendation
  slug: knewton-onboard-learner-and-recommend
  url: https://artifacts.apis.io/knewton/skills/knewton-onboard-learner-and-recommend.md
- name: Stream student events and track goal progress
  slug: knewton-stream-events-and-track-progress
  url: https://artifacts.apis.io/knewton/skills/knewton-stream-events-and-track-progress.md
slug: knewton
tags:
- Company
- Consumer
- Education
- EdTech
- Adaptive Learning
- Learning Analytics
- Machine Learning
- Recommendations
- Courseware
- Higher Education
website: https://www.knewton.com/
---
