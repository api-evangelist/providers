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
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.8
  scored_at: '2026-12-26'
api_count: 3
apis:
- description: DRM, CMS, and content-monitoring API for managing rights assets, collections, and whitelists, tracking infringing copies across platforms, and running takedowns. Bearer API-key authentication; rate li
  name: Pex Discovery API
  slug: pex-discovery-api
- description: Real-time API that classifies whether an audio track was created by an AI music generator (Suno, Udio, Boomy, ElevenLabs, and others) or a human artist, returning an is_ai flag, a confidence score, an
  name: Pex AI Song Detector API
  slug: pex-ai-song-detector-api
- description: 'Real-time automatic content recognition (ACR) API for identifying music from audio fingerprints against a registry of 120M+ recordings, resilient to tempo, pitch, and partial-obscuring modifications. '
  name: Pex Search API
  slug: pex-search-api
artifact_total: 7
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://pex.com/feed/
- group: company
  title: ''
  type: Website
  url: https://pex.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.pex.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.pex.com
- group: docs
  title: ''
  type: APIReference
  url: https://docs.api.pex.com
- group: start
  title: ''
  type: SignUp
  url: https://drm.pex.com/settings/api-keys
- group: auth
  href: https://artifacts.apis.io/pex/authentication/pex-authentication.yml
  title: ''
  type: Authentication
  url: authentication/pex-authentication.yml
- group: agent
  href: https://artifacts.apis.io/pex/mcp/pex-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/pex-mcp.yml
- group: agent
  href: https://artifacts.apis.io/pex/well-known/pex-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/pex-well-known.yml
- group: design
  href: https://artifacts.apis.io/pex/conventions/pex-conventions.yml
  title: ''
  type: Conventions
  url: conventions/pex-conventions.yml
- group: design
  href: https://artifacts.apis.io/pex/errors/pex-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/pex-problem-types.yml
- group: design
  href: https://artifacts.apis.io/pex/lifecycle/pex-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/pex-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/pex/conformance/pex-conformance.yml
  title: ''
  type: Conformance
  url: conformance/pex-conformance.yml
- group: auth
  href: https://artifacts.apis.io/pex/security/pex-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pex-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/pex/llms/pex-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/pex-llms.txt
- group: build
  href: https://artifacts.apis.io/pex/packages/pex-packages.yml
  title: ''
  type: Packages
  url: packages/pex-packages.yml
- group: build
  href: https://artifacts.apis.io/pex/packages/pex-packages.yml
  title: ''
  type: SDKs
  url: packages/pex-packages.yml
- group: agent
  href: https://artifacts.apis.io/pex/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/pex/changelog/pex-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/pex-changelog.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Pexeso
- group: company
  title: ''
  type: Blog
  url: https://pex.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://pex.com/contact/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pex.com/privacy-policy/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.pex.com/search/sdk-integration/getting-started/
- group: other
  href: https://artifacts.apis.io/pex/privacy/pex-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/pex-privacy-policy.yml
created: '2026-07-17'
description: 'Pex (part of Vobile since April 2025) is a content-identification and digital-rights technology company whose APIs identify recordings, compositions, and AI-generated music across digital platforms. Pex operates three developer-facing APIs: a Discovery / DRM & CMS API (api.pex.com) for managing rights assets, monitoring infringing copies, and running takedowns; a real-time Search API for automatic content recognition (ACR) that fingerprints and matches audio even when it has been sped up, slowed down, pitch-shifted, or partially obscured against a registry of 120M+ indexed recordings; and an AI Song Detector API (api.ae.pex.com) that classifies whether a track was generated by an AI music model such as Suno, Udio, Boomy, or ElevenLabs. Pex also publishes a hosted MCP server (mcp.pex.com) exposing the AI Song Detector to agents. Customers include streaming platforms, distributors, publishers, production-music libraries, and collection societies.'
image: https://pex.com/favicon.ico
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.pex.com over HTTP; 2 tools listed.
  name: Vobile MCP (Pex AI Song Detector)
  slug: vobile-mcp-pex-ai-song-detector
modified: '2026-10-06'
name: Pex
nav: Providers
network: true
overview: 'Pex is listed with 3 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Developer Tools, Content Identification, Digital Rights Management, and Music.


  Pex''s developer surface includes documentation, API reference, signup flow, authentication, changelog, engineering blog, support, and 18 more developer resources.'
random_paper: 13
score:
  band: thin
  composite: 27.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.01
      facet: regulatory
      mean: 15.1
      score: 15.0
      weight: 0.15
    base: 27.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.52
  coverage:
    artifact_dirs: 18
    catalog_earned: 40.0
    catalog_earned_first_party: 0.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 69.8
    discoverability: 80.0
    operational_transparency: 19.0
  previous_composite: 27.5
  provenance:
    conformance: derived
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/pex/pex-2026-09-02T151123.png
security:
- kind: authentication
  name: Pex Authentication
  slug: pex-authentication
  summary_line: http/oauth2 · 3 schemes
- kind: domain-security
  name: Pex Domain Security
  slug: pex-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 1
skills:
- name: pex-ai-song-detector
  slug: pex-ai-song-detector
  url: https://artifacts.apis.io/pex/skills/pex-ai-song-detector.md
slug: pex
tags:
- Company
- Developer Tools
- Content Identification
- Digital Rights Management
- Music
- Audio Recognition
- Artificial Intelligence
- Content Recognition
- Media
- MCP
website: https://pex.com
---
