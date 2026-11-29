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
  band_gated_from: agent-native
  dimensions:
    agent_card: conformant
    agent_skills: derived
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    pagination_ratio: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 46.0
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 8
  human_in_the_loop: 0
  name: GenMagic Agentic Access
  operation_count: 16
  slug: genmagic-agentic-access
  summary_line: 16 operations · 8 acting
api_count: 1
apis:
- baseURL: https://genmagic.co
  baseurl_source: declared
  description: The Agent API from GenMagic — 1 operation(s) for agent.
  name: GenMagic Agent API
  slug: genmagic-agent-api
- baseURL: https://genmagic.co
  baseurl_source: declared
  description: The Audio API from GenMagic — 2 operation(s) for audio.
  name: GenMagic Audio API
  slug: genmagic-audio-api
- baseURL: https://genmagic.co
  baseurl_source: declared
  description: The Benchmarks API from GenMagic — 2 operation(s) for benchmarks.
  name: GenMagic Benchmarks API
  slug: genmagic-benchmarks-api
- baseURL: https://genmagic.co
  baseurl_source: declared
  description: The Images API from GenMagic — 2 operation(s) for images.
  name: GenMagic Images API
  slug: genmagic-images-api
- baseURL: https://genmagic.co
  baseurl_source: declared
  description: The Models API from GenMagic — 3 operation(s) for models.
  name: GenMagic Models API
  slug: genmagic-models-api
- baseURL: https://genmagic.co
  baseurl_source: declared
  description: The Text API from GenMagic — 1 operation(s) for text.
  name: GenMagic Text API
  slug: genmagic-text-api
- baseURL: https://genmagic.co
  baseurl_source: declared
  description: The Usage API from GenMagic — 1 operation(s) for usage.
  name: GenMagic Usage API
  slug: genmagic-usage-api
- baseURL: https://genmagic.co
  baseurl_source: declared
  description: The Videos API from GenMagic — 3 operation(s) for videos.
  name: GenMagic Videos API
  slug: genmagic-videos-api
- baseURL: https://genmagic.co
  baseurl_source: declared
  description: The Chat Completions API from GenMagic — 1 operation(s) for chat completions.
  name: GenMagic Chat Completions API
  slug: genmagic-chat-completions-api
artifact_total: 15
common:
- group: agent
  href: https://artifacts.apis.io/genmagic/agentic-access/genmagic-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/genmagic-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/genmagic/plans/genmagic-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/genmagic-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/genmagic/rules/genmagic-rules.yml
  title: ''
  type: Spectral
  url: rules/genmagic-rules.yml
- group: agent
  href: https://artifacts.apis.io/genmagic/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/genmagic/errors/genmagic-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/genmagic-problem-types.yml
- group: design
  href: https://artifacts.apis.io/genmagic/conformance/genmagic-conformance.yml
  title: ''
  type: Conformance
  url: conformance/genmagic-conformance.yml
- group: agent
  href: https://artifacts.apis.io/genmagic/llms/genmagic-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/genmagic-llms.txt
- group: other
  href: https://artifacts.apis.io/genmagic/a2a/genmagic-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/genmagic-a2a.yml
- group: agent
  href: https://artifacts.apis.io/genmagic/well-known/genmagic-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/genmagic-well-known.yml
- group: other
  href: https://artifacts.apis.io/genmagic/hosts/genmagic-hosts.yml
  title: ''
  type: Hosts
  url: hosts/genmagic-hosts.yml
- group: other
  href: https://artifacts.apis.io/genmagic/vendors/genmagic-vendors.yml
  title: ''
  type: Vendors
  url: vendors/genmagic-vendors.yml
- group: build
  href: https://artifacts.apis.io/genmagic/packages/genmagic-packages.yml
  title: ''
  type: SDKs
  url: packages/genmagic-packages.yml
- group: build
  href: https://artifacts.apis.io/genmagic/packages/genmagic-packages.yml
  title: ''
  type: Packages
  url: packages/genmagic-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://genmagic.co/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://genmagic.co/legal/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://genmagic.co/pricing
- group: start
  title: ''
  type: Login
  url: https://genmagic.co/login
- group: company
  title: ''
  type: Blog
  url: https://genmagic.co/blog
- group: auth
  href: https://artifacts.apis.io/genmagic/authentication/genmagic-authentication.yml
  title: ''
  type: Authentication
  url: authentication/genmagic-authentication.yml
- group: auth
  href: https://artifacts.apis.io/genmagic/security/genmagic-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/genmagic-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://genmagic.co
- group: docs
  title: ''
  type: Documentation
  url: https://genmagic.co/developers
created: '2026-11-08'
description: GenMagic is a studio that provides a single subscription to access over 90 generative AI models for text, code, images, video, audio, music, and speech. Users can generate content with OpenAI‑compatible endpoints for chat, images, audio speech, and video, and the platform automatically routes prompts to the best model, including the latest releases.
image: https://genmagic.co/opengraph-image
layout: provider
modified: '2026-11-08'
name: GenMagic
nav: Providers
network: true
overview: 'GenMagic publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Agent API, Audio API, Benchmarks API, and 6 more. Tagged areas include Company, Artificial Intelligence, Generative AI, Media, and Subscription.


  The GenMagic catalog on APIs.io includes 1 Spectral governance ruleset.


  GenMagic''s developer surface includes pricing, engineering blog, authentication, documentation, and 18 more developer resources.'
plans:
- name: GenMagic Plans Pricing
  plan_count: 4
  slug: genmagic-plans-pricing
random_paper: 21
rules:
- authorship: generated
  effective_rule_count: 89
  extends:
  - spectral:oas
  name: GenMagic API Rules
  rule_count: 48
  severity_counts:
    error: 46
    hint: 0
    info: 1
    warn: 1
  slug: genmagic-rules
score:
  band: developing
  composite: 41.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.09
      facet: regulatory
      mean: 17.9
      score: 17.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 42.21
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 41.41
  coverage:
    artifact_dirs: 18
    catalog_earned: 53.5
    catalog_earned_first_party: 12.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 55.3
    developer_ergonomics: 32.7
    discoverability: 73.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 41.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 9
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 17.3
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: GenMagic Authentication
  slug: genmagic-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: GenMagic Domain Security
  slug: genmagic-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: genmagic-create-video-workflow
  slug: genmagic-create-video-workflow
slug: genmagic
tags:
- Company
- Artificial Intelligence
- Generative AI
- Media
- Subscription
website: https://genmagic.co
---
