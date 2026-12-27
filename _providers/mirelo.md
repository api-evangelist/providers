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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: platform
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
    spec_presence: false
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Self-serve REST API to generate and edit sound effects from video or text. Bearer-token (API key) auth; JSON request/response returning generated audio asset URLs; synchronous and asynchronous (job-po
  name: Mirelo SFX API
  slug: mirelo-sfx-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/mirelo/plans/mirelo-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mirelo-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://mirelo.ai
- group: docs
  title: ''
  type: Documentation
  url: https://mirelo.ai/api-docs
- group: docs
  title: ''
  type: APIReference
  url: https://mirelo.ai/api-docs
- group: company
  title: ''
  type: Blog
  url: https://mirelo.ai/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://mirelo.ai/feed.xml
- group: commercial
  title: ''
  type: Pricing
  url: https://mirelo.ai/pricing
- group: operate
  title: ''
  type: Support
  url: https://mirelo.ai/support
- group: start
  title: ''
  type: SignUp
  url: https://mirelo.ai/sfx
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mirelo.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mirelo.ai/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/mirelo-ai
- group: operate
  title: ''
  type: StatusPage
  url: https://status.mirelo.ai
- group: auth
  href: https://artifacts.apis.io/mirelo/authentication/mirelo-authentication.yml
  title: ''
  type: Authentication
  url: authentication/mirelo-authentication.yml
- group: design
  href: https://artifacts.apis.io/mirelo/conventions/mirelo-conventions.yml
  title: ''
  type: Conventions
  url: conventions/mirelo-conventions.yml
- group: design
  href: https://artifacts.apis.io/mirelo/lifecycle/mirelo-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/mirelo-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/mirelo/changelog/mirelo-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/mirelo-changelog.yml
- group: build
  href: https://artifacts.apis.io/mirelo/packages/mirelo-packages.yml
  title: ''
  type: Packages
  url: packages/mirelo-packages.yml
- group: build
  href: https://artifacts.apis.io/mirelo/packages/mirelo-packages.yml
  title: ''
  type: SDKs
  url: packages/mirelo-packages.yml
- group: agent
  href: https://artifacts.apis.io/mirelo/mcp/mirelo-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/mirelo-mcp.yml
- group: design
  href: https://artifacts.apis.io/mirelo/components/mirelo-components.yml
  title: ''
  type: Components
  url: components/mirelo-components.yml
- group: auth
  href: https://artifacts.apis.io/mirelo/security/mirelo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mirelo-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/mirelo/llms/mirelo-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mirelo-llms.txt
- group: commercial
  href: https://artifacts.apis.io/mirelo/terms/mirelo-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/mirelo-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/mirelo/privacy/mirelo-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/mirelo-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/mirelo/eligibility/mirelo-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/mirelo-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/mirelo/ai-preferences/mirelo-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/mirelo-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/mirelo/data-license/mirelo-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/mirelo-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/mirelo-ai/mirelo-plugins
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/mirelo-ai/kiro-power
created: '2026-07-17'
description: Mirelo is a Berlin-based AI research lab building state-of-the-art audio foundation models for visual media. Its flagship Mirelo SFX model generates production-ready, perfectly synced sound effects directly from video (or from text prompts) with no background-music noise, plus iterative editing, audio inpainting, sound extension, and a multi-instrument Audio-to-MIDI model. Mirelo ships a self-serve REST API (https://api.mirelo.ai/v2/), the Mirelo Studio web app, official Node.js and Python SDKs, and editor plugins for Adobe Premiere Pro, DaVinci Resolve, Reaper, and Roblox Studio. The models are also distributed on fal.ai, Replicate, and Runware. Founded by musicians-turned-AI researchers from Amazon, Google Brain, Max Planck and ETH Zurich, Mirelo raised a $41M seed round co-led by Index Ventures and Andreessen Horowitz in December 2025.
image: https://mirelo.ai/opengraph-image.png
layout: provider
modified: '2026-07-20'
name: Mirelo
nav: Providers
network: true
overview: 'Mirelo is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Audio, Sound Effects, and Generative AI.


  Mirelo''s developer surface includes documentation, API reference, engineering blog, pricing, support, signup flow, authentication, and 23 more developer resources.'
plans:
- name: Mirelo Plans Pricing
  plan_count: 6
  slug: mirelo-plans-pricing
random_paper: 8
score:
  band: thin
  composite: 36.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 17.9
      score: 15.2
      weight: 0.15
    base: 37.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.66
  coverage:
    artifact_dirs: 22
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 76.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 48.1
    discoverability: 71.7
    operational_transparency: 38.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - germany
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - dach
    - europe
  previous_composite: 36.7
  provenance:
    mcp: third-party
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/mirelo/mirelo-2026-08-07T183717.png
security:
- kind: authentication
  name: Mirelo Authentication
  slug: mirelo-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Mirelo Domain Security
  slug: mirelo-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: mirelo
tags:
- Company
- Artificial Intelligence
- Audio
- Sound Effects
- Generative AI
- Video
- Text to Audio
- Audio to MIDI
- Machine Learning
website: https://mirelo.ai
---
