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
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: false
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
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
  score: 28.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 8
  human_in_the_loop: 2
  name: Songtradr Agentic Access
  operation_count: 19
  slug: songtradr-agentic-access
  summary_line: 19 operations · 8 acting · 2 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.songtradr.com
  baseurl_source: declared
  conformant_ops: 1
  description: The allowed-values API from Songtradr — 1 operation(s) for allowed-values.
  name: Songtradr Allowed Values API
  slug: songtradr-allowed-values-api
- baseURL: https://api.songtradr.com
  baseurl_source: declared
  description: The similarity-vector-controller API from Songtradr — 1 operation(s) for similarity-vector-controller.
  name: Songtradr Similarity Vector Controller API
  slug: songtradr-similarity-vector-controller-api
- baseURL: https://api.songtradr.com
  baseurl_source: declared
  description: The user API from Songtradr — 15 operation(s) for user.
  name: Songtradr User API
  slug: songtradr-user-api
artifact_total: 14
collections:
- collection_type: open
  name: Songtradr Allowed Values API
  slug: open-songtradr-allowed-values-api
- collection_type: open
  name: Songtradr Similarity Vector Controller API
  slug: open-songtradr-similarity-vector-controller-api
- collection_type: open
  name: Songtradr User API
  slug: open-songtradr-user-api
common:
- group: agent
  href: https://artifacts.apis.io/songtradr/mcp/songtradr-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/songtradr-mcp.yml
- group: agent
  href: https://artifacts.apis.io/songtradr/agentic-access/songtradr-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/songtradr-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/songtradr/security/songtradr-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/songtradr-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.songtradr.com/
- group: docs
  title: ''
  type: Documentation
  url: https://api.songtradr.com/swagger-ui.html
- group: docs
  title: ''
  type: APIReference
  url: https://api.songtradr.com/v3/api-docs
- group: start
  title: ''
  type: GettingStarted
  url: https://api.songtradr.com/swagger-ui.html
- group: operate
  title: ''
  type: Support
  url: https://support.songtradr.com/hc/en-us
- group: operate
  title: ''
  type: HelpCenter
  url: https://helpdesk.songtradr.com/
- group: company
  title: ''
  type: Blog
  url: https://www.songtradr.com/blog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/songtradr
- group: commercial
  title: ''
  type: Pricing
  url: https://www.songtradr.com/pro
- group: start
  title: ''
  type: SignUp
  url: https://www.songtradr.com/signup/personal
- group: start
  title: ''
  type: Login
  url: https://www.songtradr.com/signin
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.songtradr.com/legals/termsofuse
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.songtradr.com/legals/privacypolicy
- group: build
  href: https://artifacts.apis.io/songtradr/packages/songtradr-packages.yml
  title: ''
  type: Packages
  url: packages/songtradr-packages.yml
- group: build
  href: https://artifacts.apis.io/songtradr/packages/songtradr-packages.yml
  title: ''
  type: SDKs
  url: packages/songtradr-packages.yml
- group: auth
  href: https://artifacts.apis.io/songtradr/authentication/songtradr-authentication.yml
  title: ''
  type: Authentication
  url: authentication/songtradr-authentication.yml
- group: design
  href: https://artifacts.apis.io/songtradr/conventions/songtradr-conventions.yml
  title: ''
  type: Conventions
  url: conventions/songtradr-conventions.yml
- group: design
  href: https://artifacts.apis.io/songtradr/errors/songtradr-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/songtradr-problem-types.yml
- group: design
  href: https://artifacts.apis.io/songtradr/data-model/songtradr-data-model.yml
  title: ''
  type: DataModel
  url: data-model/songtradr-data-model.yml
- group: design
  href: https://artifacts.apis.io/songtradr/conformance/songtradr-conformance.yml
  title: ''
  type: Conformance
  url: conformance/songtradr-conformance.yml
- group: design
  href: https://artifacts.apis.io/songtradr/lifecycle/songtradr-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/songtradr-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/songtradr/llms/songtradr-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/songtradr-llms.txt
- group: agent
  href: https://artifacts.apis.io/songtradr/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: other
  href: https://artifacts.apis.io/songtradr/overlays/songtradr-api-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/songtradr-api-overlay.yaml
- group: operate
  href: https://artifacts.apis.io/songtradr/rate-limits/songtradr-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/songtradr-rate-limits.yml
created: '2026-08-02'
description: 'Songtradr is a Santa Monica, California B2B music company that builds licensing, rights and music-data infrastructure for brands, agencies, digital platforms, artists and rightsholders. Founded in 2014, it operates a global sync-licensing marketplace alongside acquired businesses including Bandcamp, 7digital, MassiveMusic, Big Sync Music and the AI music-metadata company Musicube. Its public developer surface is the Songtradr API — a JWT-authenticated REST API, documented with a live OpenAPI 3.1 description, that returns deep music metadata (musical features, genre predictions, tags, taggrams, tag strengths, contributors, similarity vectors) and drives auto-tagging: rightsholders upload audio through a presigned S3 link and Songtradr''s models classify it against a taxonomy of 350+ descriptive tags across 30+ categories, then expose semantic search over the results. First-party API clients are published for Python, JavaScript/Node and Ruby.'
image: https://avatars.githubusercontent.com/u/61609417?v=4
layout: provider
modified: '2026-08-02'
name: Songtradr
nav: Providers
network: true
overview: 'Songtradr publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Allowed Values API, Similarity Vector Controller API, and User API. Tagged areas include Music, Music Licensing, Sync Licensing, Music Metadata, and Audio Tagging.


  The Songtradr catalog on APIs.io includes 1 Spectral governance ruleset.


  Songtradr''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 21 more developer resources.'
random_paper: 20
rate_limits:
- limit_count: 1
  name: Songtradr Rate Limits
  slug: songtradr-rate-limits
rules:
- authorship: generated
  effective_rule_count: 111
  extends:
  - spectral:oas
  name: Songtradr API Rules
  rule_count: 70
  severity_counts:
    error: 55
    hint: 0
    info: 3
    warn: 12
  slug: songtradr-rules
score:
  band: thin
  composite: 36.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.69
      facet: regulatory
      mean: 15.1
      score: 10.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 37.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.24
  coverage:
    artifact_dirs: 25
    catalog_earned: 49.5
    catalog_earned_first_party: 8.0
    catalog_gap: 65.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 61.5
    developer_ergonomics: 48.3
    discoverability: 73.2
    operational_transparency: 23.8
  previous_composite: 36.2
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
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/songtradr/songtradr-2026-08-17T082014.png
security:
- kind: authentication
  name: Songtradr Authentication
  slug: songtradr-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Songtradr Domain Security
  slug: songtradr-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 3
skills:
- name: Auto-tag a music catalog with Songtradr
  slug: songtradr-auto-tag-a-catalog
  url: https://artifacts.apis.io/songtradr/skills/songtradr-auto-tag-a-catalog.md
- name: Manage a Songtradr account and API access
  slug: songtradr-manage-account-and-access
  url: https://artifacts.apis.io/songtradr/skills/songtradr-manage-account-and-access.md
- name: Search and analyze recordings with Songtradr
  slug: songtradr-search-and-analyze-recordings
  url: https://artifacts.apis.io/songtradr/skills/songtradr-search-and-analyze-recordings.md
slug: songtradr
tags:
- Music
- Music Licensing
- Sync Licensing
- Music Metadata
- Audio Tagging
- Semantic Search
- Machine Learning
- Media
- Entertainment
- Rights Management
- Audio
website: https://www.songtradr.com/
---
