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
  band: agent-aware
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
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.4
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Motion Elements Agentic Access
  operation_count: 21
  slug: motion-elements-agentic-access
  summary_line: 21 operations · 1 acting
api_count: 1
apis:
- baseURL: https://api.motionelements.com/v2
  baseurl_source: declared
  description: Authenticated account details.
  name: Motion Elements Account API
  slug: motion-elements-account-api
- baseURL: https://api.motionelements.com/v2
  baseurl_source: declared
  description: Retrieve individual marketplace elements.
  name: Motion Elements API
  slug: motion-elements-elements-api
- baseURL: https://api.motionelements.com/v2
  baseurl_source: declared
  description: 'Reference metadata: media types, categories, software versions, and music facets.'
  name: Motion Elements Media types API
  slug: motion-elements-media-types-api
- baseURL: https://api.motionelements.com/v2
  baseurl_source: declared
  conformant_ops: 0
  description: Search the marketplace across media types.
  name: Motion Elements Search API
  slug: motion-elements-search-api
artifact_total: 14
collections:
- collection_type: open
  name: MotionElements Marketplace Account API
  slug: open-motion-elements-account-api
- collection_type: open
  name: MotionElements Marketplace Account Elements API
  slug: open-motion-elements-elements-api
- collection_type: open
  name: MotionElements Marketplace Account Media types API
  slug: open-motion-elements-media-types-api
- collection_type: open
  name: MotionElements Marketplace Account Search API
  slug: open-motion-elements-search-api
common:
- group: other
  href: https://artifacts.apis.io/motion-elements/capabilities/motion-elements-capability-edges.yml
  title: Motion Elements Business Capability Map
  type: CapabilityMap
  url: capabilities/motion-elements-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/motion-elements/overlays/motion-elements-openapi-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/motion-elements-openapi-overlay.yaml
- group: auth
  href: https://artifacts.apis.io/motion-elements/security/motion-elements-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/motion-elements-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/motion-elements/agentic-access/motion-elements-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/motion-elements-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/motion-elements/authentication/motion-elements-authentication.yml
  title: ''
  type: Authentication
  url: authentication/motion-elements-authentication.yml
- group: company
  title: ''
  type: Website
  url: https://motionelements.com
- group: design
  href: https://artifacts.apis.io/motion-elements/conventions/motion-elements-conventions.yml
  title: ''
  type: Conventions
  url: conventions/motion-elements-conventions.yml
- group: design
  href: https://artifacts.apis.io/motion-elements/conformance/motion-elements-conformance.yml
  title: ''
  type: Conformance
  url: conformance/motion-elements-conformance.yml
- group: design
  href: https://artifacts.apis.io/motion-elements/lifecycle/motion-elements-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/motion-elements-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/motion-elements/mcp/motion-elements-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/motion-elements-mcp.yml
- group: agent
  href: https://artifacts.apis.io/motion-elements/llms/motion-elements-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/motion-elements-llms.txt
- group: design
  href: https://artifacts.apis.io/motion-elements/data-model/motion-elements-data-model.yml
  title: ''
  type: DataModel
  url: data-model/motion-elements-data-model.yml
- group: agent
  href: https://artifacts.apis.io/motion-elements/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.motionelements.com/developer
- group: docs
  title: ''
  type: Documentation
  url: https://api-docs.motionelements.com/
- group: docs
  title: ''
  type: APIReference
  url: https://api-docs.motionelements.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.motionelements.com/developer
- group: operate
  title: ''
  type: Support
  url: https://help.motionelements.com/
- group: company
  title: ''
  type: Blog
  url: https://www.motionelements.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/motionelements
- group: commercial
  title: ''
  type: Pricing
  url: https://www.motionelements.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.motionelements.com/signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.motionelements.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.motionelements.com/legal/privacy
- group: build
  title: ''
  type: PostmanWorkspace
  url: https://api-docs.motionelements.com/
- group: commercial
  href: https://artifacts.apis.io/motion-elements/terms/motion-elements-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/motion-elements-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/motion-elements/privacy/motion-elements-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/motion-elements-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/motion-elements/eligibility/motion-elements-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/motion-elements-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/motion-elements/ai-preferences/motion-elements-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/motion-elements-ai-preferences.yml
created: '2026-07-17'
description: 'MotionElements is a global creative-asset marketplace and AI production platform offering an unlimited-download subscription catalog of 26M+ royalty-free assets: stock video, music, sound effects, motion and editing templates (After Effects, Premiere Pro, Final Cut / Apple Motion, DaVinci Resolve, .mogrt), photos, vectors, GIFs and Lottie animations, plus Studio AI generative tools. Its Marketplace API v2 lets platforms search, retrieve, license and download from the catalog using HTTP Basic authentication (API secret key as username) over HTTPS.'
image: https://static.moele.me/img/motionelements-og-en.220830.jpg
layout: provider
modified: '2026-09-16'
name: Motion Elements
nav: Providers
network: true
overview: 'Motion Elements publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Account API, Media types API, and 2 more. Tagged areas include Media, Stock Media, Video, Music, and Sound Effects.


  The Motion Elements catalog on APIs.io includes 1 Spectral governance ruleset.


  Motion Elements'' developer surface includes authentication, documentation, API reference, getting-started guide, support, engineering blog, pricing, and 22 more developer resources.'
random_paper: 8
rules:
- authorship: generated
  effective_rule_count: 97
  extends:
  - spectral:oas
  name: Motion Elements API Rules
  rule_count: 56
  severity_counts:
    error: 50
    hint: 0
    info: 1
    warn: 5
  slug: motion-elements-rules
score:
  band: developing
  composite: 45.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.08
      facet: regulatory
      mean: 17.9
      score: 18.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 46.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.57
  coverage:
    artifact_dirs: 32
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 73.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 18.2
    contract_quality: 55.4
    developer_ergonomics: 62.2
    discoverability: 73.2
    operational_transparency: 4.8
  previous_composite: 45.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/motion-elements/motion-elements-2026-08-07T184326.png
security:
- kind: authentication
  name: Motion Elements Authentication
  slug: motion-elements-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Motion Elements Domain Security
  slug: motion-elements-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 2
skills:
- name: Discover MotionElements media taxonomy
  slug: motion-elements-discover-media-taxonomy
  url: https://artifacts.apis.io/motion-elements/skills/motion-elements-discover-media-taxonomy.md
- name: Search and retrieve a MotionElements asset
  slug: motion-elements-search-and-license
  url: https://artifacts.apis.io/motion-elements/skills/motion-elements-search-and-license.md
slug: motion-elements
tags:
- Media
- Stock Media
- Video
- Music
- Sound Effects
- Templates
- Marketplace
- Creative Assets
- Generative AI
- Search
- Company
website: https://motionelements.com
---
