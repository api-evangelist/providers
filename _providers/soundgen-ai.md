---
access_model:
  confidence: high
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
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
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
    dynamic_client_registration: true
    error_semantics: documented
    event_surface_described: false
    idempotency: documented
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 31.5
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: 'REST API (v1.0.0) for generating songs, loops, sound effects, stems, voice clones and speech, and for managing projects, musicians, style lists, taste and credits in SoundGen. Requests use an API key '
  name: SoundGen REST API
  slug: soundgen-ai-api
- description: Remote MCP server (Streamable HTTP) exposing SoundGen tools such as import_song_json, validate_song_json and export_song_json; clients sign in with OAuth 2.1 + PKCE or send a SoundGen API key. tools/l
  name: SoundGen MCP Server
  slug: soundgen-ai-mcp-server
artifact_total: 10
common:
- group: operate
  href: https://artifacts.apis.io/soundgen-ai/rate-limits/soundgen-ai-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/soundgen-ai-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/soundgen-ai/plans/soundgen-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/soundgen-ai-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/soundgen-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/soundgen-ai/changelog/soundgen-ai-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/soundgen-ai-changelog.yml
- group: design
  href: https://artifacts.apis.io/soundgen-ai/conventions/soundgen-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/soundgen-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/soundgen-ai/conventions/soundgen-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/soundgen-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/soundgen-ai/authentication/soundgen-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/soundgen-ai-authentication.yml
- group: operate
  href: https://artifacts.apis.io/soundgen-ai/lifecycle/soundgen-ai-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/soundgen-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/soundgen-ai/lifecycle/soundgen-ai-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/soundgen-ai-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/soundgen-ai/errors/soundgen-ai-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/soundgen-ai-error-codes.yml
- group: design
  href: https://artifacts.apis.io/soundgen-ai/conformance/soundgen-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/soundgen-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/soundgen-ai/llms/soundgen-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/soundgen-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/soundgen-ai/mcp/soundgen-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/soundgen-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/soundgen-ai/well-known/soundgen-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/soundgen-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/soundgen-ai/hosts/soundgen-ai-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/soundgen-ai-hosts.yml
- group: build
  href: https://artifacts.apis.io/soundgen-ai/integrations/soundgen-ai-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/soundgen-ai-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/soundgen-ai/vendors/soundgen-ai-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/soundgen-ai-vendors.yml
- group: build
  href: https://artifacts.apis.io/soundgen-ai/packages/soundgen-ai-packages.yml
  title: ''
  type: SDKs
  url: packages/soundgen-ai-packages.yml
- group: build
  href: https://artifacts.apis.io/soundgen-ai/packages/soundgen-ai-packages.yml
  title: ''
  type: Packages
  url: packages/soundgen-ai-packages.yml
- group: company
  title: ''
  type: Website
  url: https://soundgen.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://soundgen.ai/api
- group: docs
  title: ''
  type: APIReference
  url: https://soundgen.ai/api
- group: start
  title: ''
  type: GettingStarted
  url: https://soundgen.ai/auth
- group: start
  title: ''
  type: SignUp
  url: https://soundgen.ai/auth
- group: start
  title: ''
  type: Login
  url: https://soundgen.ai/auth
- group: commercial
  title: ''
  type: Pricing
  url: https://soundgen.ai/pricing
- group: company
  title: ''
  type: Blog
  url: https://soundgen.ai/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://soundgen.ai/changelog
- group: operate
  title: ''
  type: StatusPage
  url: https://soundgen.ai/status
- group: operate
  title: ''
  type: Support
  url: https://soundgen.ai/contact
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/soundgen
- group: commercial
  title: ''
  type: TermsOfService
  url: https://soundgen.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://soundgen.ai/privacy
- group: agent
  title: ''
  type: LLMsTxt
  url: https://soundgen.ai/llms.txt
- group: auth
  href: https://artifacts.apis.io/soundgen-ai/security/soundgen-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/soundgen-ai-domain-security.yml
coverage:
  checked: '2026-12-24'
  detail: soundgen.ai/api documents 48 REST endpoints at https://soundgen.ai/api/api-v1 and an MCP server, but publishes no OpenAPI (the API root lists endpoints as strings, /openapi.json etc. return 404 NOT_FOUND) and the MCP tools/list returns 401 without a key.
  evidence:
  - status: 200
    url: https://soundgen.ai/api
  - status: 200
    url: https://soundgen.ai/api/api-v1
  - status: 404
    url: https://soundgen.ai/api/api-v1/openapi.json
  - status: 401
    url: https://soundgen.ai/api/mcp-server
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-24'
description: SoundGen (soundgen.ai) is an AI music studio from AW3 Technology, Inc. It generates songs, loops and sound effects from a text prompt, using ElevenLabs Music for vocals and lyrics or Stable Audio for instrumentals and sound design. You can then arrange, mix and master the result in a multi-track DAW that runs in the browser, with an AI agent that edits the session. Developers get a REST API and an MCP server, both documented at soundgen.ai/api, plus a Claude skill and a Claude Code plugin. Usage is paid for with one-time credit packs. It is not Envato's SoundGen or Audio Design Desk's SoundGen.
examples:
- key_count: 2
  name: SoundGen Api V1 Health
  slug: soundgen-ai-api-v1-health
image: https://soundgen.ai/og-image.png
json_schemas:
- name: SoundGen Song JSON v1
  property_count: 16
  slug: soundgen-ai-song-v1
layout: provider
mcp_servers:
- description: SoundGen's own hosted MCP server (Streamable HTTP). Per its docs it lets AI agents work with sounds, projects, AI musicians and audio generation. A second endpoint, /api/mcp-studio, serves only the St
  name: SoundGen MCP Server
  slug: soundgen
modified: '2026-12-24'
name: SoundGen
nav: Providers
network: true
overview: 'SoundGen is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Music Generation, Audio, and Generative AI.


  SoundGen''s developer surface includes changelog, authentication, documentation, API reference, getting-started guide, signup flow, pricing, and 28 more developer resources.'
plans:
- name: SoundGen Plans Pricing
  plan_count: 6
  slug: soundgen-ai-plans-pricing
random_paper: 34
rate_limits:
- limit_count: 4
  name: SoundGen Rate Limits
  slug: soundgen-ai-rate-limits
score:
  band: developing
  composite: 46.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.08
      facet: regulatory
      mean: 17.9
      score: 17.4
      weight: 0.15
    base: 46.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.59
  coverage:
    artifact_dirs: 21
    catalog_earned: 70.0
    catalog_earned_first_party: 24.0
    catalog_gap: 45.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 14.3
    developer_ergonomics: 60.5
    discoverability: 75.0
    operational_transparency: 69.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    conformance: first-party
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: SoundGen Authentication
  slug: soundgen-ai-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: SoundGen Domain Security
  slug: soundgen-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: soundgen
  slug: soundgen-ai-soundgen
  url: https://artifacts.apis.io/soundgen-ai/skills/soundgen-ai-soundgen.md
slug: soundgen-ai
tags:
- Company
- Artificial Intelligence
- Music Generation
- Audio
- Generative AI
- DAW
- Sound Effects
- MCP
website: https://soundgen.ai/
---
