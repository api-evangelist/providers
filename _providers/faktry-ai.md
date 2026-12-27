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
    agent_card: false
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 39.8
  scored_at: '2026-12-26'
api_count: 2
apis:
- baseURL: https://faktry.ai
  baseurl_source: declared
  description: The Audio API from faktry — 12 operation(s) for audio.
  name: faktry Audio API
  slug: faktry-ai-audio-api
- baseURL: https://faktry.ai
  baseurl_source: declared
  description: The Image API from faktry — 21 operation(s) for image.
  name: faktry Image API
  slug: faktry-ai-image-api
- baseURL: https://faktry.ai
  baseurl_source: declared
  description: The Pdf API from faktry — 9 operation(s) for pdf.
  name: faktry PDF API
  slug: faktry-ai-pdf-api
- baseURL: https://faktry.ai
  baseurl_source: declared
  description: The Video API from faktry — 27 operation(s) for video.
  name: faktry Video API
  slug: faktry-ai-video-api
- baseURL: https://faktry.ai
  baseurl_source: declared
  description: The 3 D API from faktry — 2 operation(s) for 3 d.
  name: faktry 3 D API
  slug: faktry-ai-3-d-api
artifact_total: 9
common:
- group: other
  href: https://artifacts.apis.io/faktry-ai/capabilities/faktry-ai-capability-edges.yml
  title: faktry Business Capability Map
  type: CapabilityMap
  url: capabilities/faktry-ai-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/faktry-ai/plans/faktry-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/faktry-ai-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/faktry-ai/data-model/faktry-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/faktry-ai-data-model.yml
- group: auth
  href: https://artifacts.apis.io/faktry-ai/security/faktry-ai-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/faktry-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/faktry-ai/authentication/faktry-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/faktry-ai-authentication.yml
- group: design
  href: https://artifacts.apis.io/faktry-ai/errors/faktry-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/faktry-ai-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/faktry-ai/llms/faktry-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/faktry-ai-llms.txt
- group: auth
  href: https://artifacts.apis.io/faktry-ai/well-known/faktry-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/faktry-ai-security.txt
- group: agent
  href: https://artifacts.apis.io/faktry-ai/well-known/faktry-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/faktry-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/faktry-ai/hosts/faktry-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/faktry-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/faktry-ai/vendors/faktry-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/faktry-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://faktry.ai/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://faktry.ai/legal/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/faktry
- group: auth
  href: https://artifacts.apis.io/faktry-ai/security/faktry-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/faktry-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/faktry-ai/security/faktry-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/faktry-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://faktry.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://faktry.ai/console/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://faktry.ai/pricing
- group: start
  title: ''
  type: SignUp
  url: https://faktry.ai/signup
- group: start
  title: ''
  type: Login
  url: https://faktry.ai/login
- group: start
  title: ''
  type: GettingStarted
  url: https://faktry.ai/features
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/faktry/faktry-skill
created: '2026-11-07'
description: Faktry provides an all‑in‑one AI platform for image, video, audio, PDF and 3D media. It offers 180+ AI models and 60+ media operations in a single workspace, with a pay‑as‑you‑go credit balance and no subscription. Users can generate, edit, convert and enhance content across formats, leveraging tools like Flux, Gemini, Veo, Kling and Seedance, plus a node‑workflow engine and AI Creative Agent to automate complex media pipelines.
image: https://faktry.ai/og-image.png
layout: provider
modified: '2026-11-07'
name: faktry
nav: Providers
network: true
overview: 'faktry publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 5 APIs, including Audio API, Image API, PDF API, and 2 more. Tagged areas include Artificial Intelligence, Media, Platform, Software-as-a-Service, and Image.


  faktry''s developer surface includes authentication, documentation, pricing, signup flow, getting-started guide, and 18 more developer resources.'
plans:
- name: faktry Plans Pricing
  plan_count: 7
  slug: faktry-ai-plans-pricing
random_paper: 24
score:
  band: thin
  composite: 38.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.41
      facet: regulatory
      mean: 15.1
      score: 24.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 37.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.59
  coverage:
    artifact_dirs: 14
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 54.7
    developer_ergonomics: 27.2
    discoverability: 83.9
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 38.6
  provenance:
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 6
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: faktry Authentication
  slug: faktry-ai-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: faktry Domain Security
  slug: faktry-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: faktry Vulnerability Disclosure
  slug: faktry-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: faktry-ai
tags:
- Artificial Intelligence
- Media
- Platform
- Software-as-a-Service
- Image
- Video
- Audio
- 3D
website: https://faktry.ai/
---
