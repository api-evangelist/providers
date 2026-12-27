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
    dry_run_mode: false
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
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 44.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 17
  human_in_the_loop: 0
  name: SceneFlux AI Agentic Access
  operation_count: 48
  slug: sceneflux-ai-agentic-access
  summary_line: 48 operations · 17 acting
api_count: 1
apis:
- baseURL: https://sceneflux.ai
  baseurl_source: declared
  description: The Assets API from SceneFlux AI, for assets.
  name: SceneFlux AI Assets API
  slug: sceneflux-ai-assets-api
- baseURL: https://sceneflux.ai
  baseurl_source: declared
  description: The Billing API from SceneFlux AI, for billing.
  name: SceneFlux AI Billing API
  slug: sceneflux-ai-billing-api
- baseURL: https://sceneflux.ai
  baseurl_source: declared
  description: The Catalog API from SceneFlux AI, for catalog.
  name: SceneFlux AI Catalog API
  slug: sceneflux-ai-catalog-api
- baseURL: https://sceneflux.ai
  baseurl_source: declared
  description: The Coupons API from SceneFlux AI, for coupons.
  name: SceneFlux AI Coupons API
  slug: sceneflux-ai-coupons-api
- baseURL: https://sceneflux.ai
  baseurl_source: declared
  description: The Credits API from SceneFlux AI, for credits.
  name: SceneFlux AI Credits API
  slug: sceneflux-ai-credits-api
- baseURL: https://sceneflux.ai
  baseurl_source: declared
  description: The Jobs API from SceneFlux AI, for jobs.
  name: SceneFlux AI Jobs API
  slug: sceneflux-ai-jobs-api
- baseURL: https://sceneflux.ai
  baseurl_source: declared
  description: The Media API from SceneFlux AI, for media.
  name: SceneFlux AI Media API
  slug: sceneflux-ai-media-api
- baseURL: https://sceneflux.ai
  baseurl_source: declared
  description: The Project History API from SceneFlux AI, for project history.
  name: SceneFlux AI Project History API
  slug: sceneflux-ai-project-history-api
- baseURL: https://sceneflux.ai
  baseurl_source: declared
  description: The Projects API from SceneFlux AI, for projects.
  name: SceneFlux AI Projects API
  slug: sceneflux-ai-projects-api
- baseURL: https://sceneflux.ai
  baseurl_source: declared
  description: The Queue API from SceneFlux AI, for queue.
  name: SceneFlux AI Queue API
  slug: sceneflux-ai-queue-api
- baseURL: https://sceneflux.ai
  baseurl_source: declared
  description: The Quotes API from SceneFlux AI, for quotes.
  name: SceneFlux AI Quotes API
  slug: sceneflux-ai-quotes-api
- baseURL: https://sceneflux.ai
  baseurl_source: declared
  description: The References API from SceneFlux AI, for references.
  name: SceneFlux AI References API
  slug: sceneflux-ai-references-api
- baseURL: https://sceneflux.ai
  baseurl_source: declared
  description: The Scripts API from SceneFlux AI, for scripts.
  name: SceneFlux AI Scripts API
  slug: sceneflux-ai-scripts-api
- baseURL: https://sceneflux.ai
  baseurl_source: declared
  description: The Session API from SceneFlux AI, for session.
  name: SceneFlux AI Session API
  slug: sceneflux-ai-session-api
- baseURL: https://sceneflux.ai
  baseurl_source: declared
  description: The Usage API from SceneFlux AI, for usage.
  name: SceneFlux AI Usage API
  slug: sceneflux-ai-usage-api
artifact_total: 19
common:
- group: agent
  href: https://artifacts.apis.io/sceneflux-ai/agentic-access/sceneflux-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/sceneflux-ai-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/sceneflux-ai/rules/sceneflux-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/sceneflux-ai-rules.yml
- group: agent
  href: https://artifacts.apis.io/sceneflux-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/sceneflux-ai/conventions/sceneflux-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/sceneflux-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/sceneflux-ai/conventions/sceneflux-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/sceneflux-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/sceneflux-ai/errors/sceneflux-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/sceneflux-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/sceneflux-ai/conformance/sceneflux-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sceneflux-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/sceneflux-ai/llms/sceneflux-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sceneflux-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/sceneflux-ai/well-known/sceneflux-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sceneflux-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/sceneflux-ai/hosts/sceneflux-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sceneflux-ai-hosts.yml
- group: docs
  title: ''
  type: APIReference
  url: https://sceneflux.ai/llms.txt
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/sceneflux
- group: auth
  href: https://artifacts.apis.io/sceneflux-ai/authentication/sceneflux-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/sceneflux-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/sceneflux-ai/security/sceneflux-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sceneflux-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sceneflux.ai
- group: docs
  title: ''
  type: Documentation
  url: https://sceneflux.ai/developers
- group: commercial
  title: ''
  type: Pricing
  url: https://sceneflux.ai/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sceneflux.ai/legal/terms.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sceneflux.ai/legal/privacy.html
created: '2026-12-06'
description: SceneFlux AI is a web‑based platform that transforms written scripts into fully produced long‑form videos. Users paste a script and receive a narrated 1080p video with matching footage, timed captions, motion graphics and music. The service supports multiple languages, offers voice‑over options, and provides editing tools to tweak shots before downloading. It targets creators in history, science, education and similar channels, offering a free first video and tiered pricing for higher‑volume production.
image: https://sceneflux.ai/og-image.png
layout: provider
modified: '2026-12-06'
name: SceneFlux AI
nav: Providers
network: true
overview: 'SceneFlux AI publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 15 APIs, including Assets API, Billing API, Catalog API, and 12 more. Tagged areas include Company, Video Generation, Artificial Intelligence, Automation, and Education.


  The SceneFlux AI catalog on APIs.io includes 1 Spectral governance ruleset.


  SceneFlux AI''s developer surface includes API reference, authentication, documentation, pricing, and 15 more developer resources.'
random_paper: 20
rules:
- authorship: generated
  effective_rule_count: 83
  extends:
  - spectral:oas
  name: SceneFlux AI API Rules
  rule_count: 42
  severity_counts:
    error: 36
    hint: 0
    info: 4
    warn: 2
  slug: sceneflux-ai-rules
score:
  band: thin
  composite: 33.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 18.4
      score: 17.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 34.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.21
  coverage:
    artifact_dirs: 18
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 18.2
    contract_quality: 48.0
    developer_ergonomics: 34.2
    discoverability: 73.2
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 33.2
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 15
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: SceneFlux AI Authentication
  slug: sceneflux-ai-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: SceneFlux AI Domain Security
  slug: sceneflux-ai-domain-security
  summary_line: TLSv1.3 · DMARC
slug: sceneflux-ai
tags:
- Company
- Video Generation
- Artificial Intelligence
- Automation
- Education
website: https://sceneflux.ai
---
