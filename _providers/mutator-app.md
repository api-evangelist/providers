---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: verified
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 44.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 6
  human_in_the_loop: 1
  name: Mutator Agentic Access
  operation_count: 19
  slug: mutator-app-agentic-access
  summary_line: 19 operations · 6 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://mutator.app
  baseurl_source: declared
  description: The analytics API from Mutator — 1 operation(s) for analytics.
  name: Mutator Analytics API
  slug: mutator-app-analytics-api
- baseURL: https://mutator.app
  baseurl_source: declared
  description: The approvals API from Mutator — 2 operation(s) for approvals.
  name: Mutator Approvals API
  slug: mutator-app-approvals-api
- baseURL: https://mutator.app
  baseurl_source: declared
  description: The assets API from Mutator — 1 operation(s) for assets.
  name: Mutator Assets API
  slug: mutator-app-assets-api
- baseURL: https://mutator.app
  baseurl_source: declared
  description: The automations API from Mutator — 1 operation(s) for automations.
  name: Mutator Automations API
  slug: mutator-app-automations-api
- baseURL: https://mutator.app
  baseurl_source: declared
  description: The generations API from Mutator — 2 operation(s) for generations.
  name: Mutator Generations API
  slug: mutator-app-generations-api
- baseURL: https://mutator.app
  baseurl_source: declared
  description: The hooks API from Mutator — 2 operation(s) for hooks.
  name: Mutator Hooks API
  slug: mutator-app-hooks-api
- baseURL: https://mutator.app
  baseurl_source: declared
  description: The index API from Mutator — 1 operation(s) for index.
  name: Mutator Index API
  slug: mutator-app-index-api
- baseURL: https://mutator.app
  baseurl_source: declared
  description: The media API from Mutator — 2 operation(s) for media.
  name: Mutator Media API
  slug: mutator-app-media-api
- baseURL: https://mutator.app
  baseurl_source: declared
  description: The posts API from Mutator — 1 operation(s) for posts.
  name: Mutator Posts API
  slug: mutator-app-posts-api
- baseURL: https://mutator.app
  baseurl_source: declared
  description: The runs API from Mutator — 3 operation(s) for runs.
  name: Mutator Runs API
  slug: mutator-app-runs-api
artifact_total: 18
common:
- group: other
  href: https://artifacts.apis.io/mutator-app/capabilities/mutator-app-capability-edges.yml
  title: Mutator Business Capability Map
  type: CapabilityMap
  url: capabilities/mutator-app-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/mutator-app/agentic-access/mutator-app-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/mutator-app-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/mutator-app/plans/mutator-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mutator-app-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/mutator-app/rules/mutator-app-rules.yml
  title: ''
  type: Spectral
  url: rules/mutator-app-rules.yml
- group: design
  href: https://artifacts.apis.io/mutator-app/vocabulary/mutator-app-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/mutator-app-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/mutator-app/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/mutator-app/conventions/mutator-app-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/mutator-app-conventions.yml
- group: design
  href: https://artifacts.apis.io/mutator-app/conventions/mutator-app-conventions.yml
  title: ''
  type: Conventions
  url: conventions/mutator-app-conventions.yml
- group: design
  href: https://artifacts.apis.io/mutator-app/errors/mutator-app-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/mutator-app-problem-types.yml
- group: design
  href: https://artifacts.apis.io/mutator-app/conformance/mutator-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/mutator-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/mutator-app/llms/mutator-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mutator-app-llms.txt
- group: agent
  href: https://artifacts.apis.io/mutator-app/well-known/mutator-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mutator-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/mutator-app/hosts/mutator-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mutator-app-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mutator.app/terms
- group: operate
  title: ''
  type: Support
  url: https://mutator.app/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mutator.app/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://mutator.app/pricing
- group: start
  title: ''
  type: Login
  url: https://mutator.app/login
- group: docs
  title: ''
  type: Documentation
  url: https://mutator.app/docs
- group: company
  title: ''
  type: Blog
  url: https://mutator.app/blog
- group: docs
  title: ''
  type: APIReference
  url: https://mutator.app/docs/api
- group: auth
  href: https://artifacts.apis.io/mutator-app/authentication/mutator-app-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mutator-app-authentication.yml
- group: auth
  href: https://artifacts.apis.io/mutator-app/security/mutator-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mutator-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mutator.app/
created: '2026-11-18'
description: Mutator provides an AI-powered platform that creates user‑generated content (UGC) videos for TikTok and Instagram. Brands can connect their social accounts, upload product assets, and let Mutator generate multiple video formats with AI‑driven influencers. The service offers a live API, MCP integration, and a skill‑based AI agent to automate content creation, scheduling, and publishing at scale.
image: https://mutator.app/og/mutator-make-v1.jpg
layout: provider
modified: '2026-11-18'
name: Mutator
nav: Providers
network: true
overview: 'Mutator publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Analytics API, Approvals API, Assets API, and 7 more. Tagged areas include Artificial Intelligence, Video, UGC, Marketing, and Platform.


  The Mutator catalog on APIs.io includes 1 Spectral governance ruleset.


  Mutator''s developer surface includes support, pricing, documentation, engineering blog, API reference, authentication, and 18 more developer resources.'
plans:
- name: Mutator Plans Pricing
  plan_count: 3
  slug: mutator-app-plans-pricing
random_paper: 26
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: Mutator API Rules
  rule_count: 51
  severity_counts:
    error: 48
    hint: 0
    info: 1
    warn: 2
  slug: mutator-app-rules
score:
  band: developing
  composite: 44.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 44.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 44.54
  coverage:
    artifact_dirs: 21
    catalog_earned: 54.8
    catalog_earned_first_party: 12.0
    catalog_gap: 60.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 35.6
    contract_quality: 54.0
    developer_ergonomics: 36.6
    discoverability: 73.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 44.5
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 10
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Mutator Authentication
  slug: mutator-app-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Mutator Domain Security
  slug: mutator-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 3
skills:
- name: mutator-app-generate-picture-or-clip
  slug: mutator-app-generate-picture-or-clip
  url: https://artifacts.apis.io/mutator-app/skills/mutator-app-generate-picture-or-clip.md
- name: mutator-app-hooks-manage
  slug: mutator-app-hooks-manage
  url: https://artifacts.apis.io/mutator-app/skills/mutator-app-hooks-manage.md
- name: mutator-app-start-and-monitor-run
  slug: mutator-app-start-and-monitor-run
  url: https://artifacts.apis.io/mutator-app/skills/mutator-app-start-and-monitor-run.md
slug: mutator-app
tags:
- Artificial Intelligence
- Video
- UGC
- Marketing
- Platform
website: https://mutator.app/
---
