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
  - scopes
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
    cli: three_quarters
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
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
  score: 31.2
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Hosted ChatCut Cloud MCP server that lets AI agents list, open and edit ChatCut projects, upload media, edit timelines, transcripts and captions, generate images, video, voice, music and sound effects
  name: ChatCut Hosted MCP Server
  slug: chatcut-hosted-mcp
- description: Public, read-only MCP server over the published ChatCut help corpus, with search and fetch tools that return canonical and Markdown documentation URLs. No account access or actions.
  name: ChatCut Docs MCP Server
  slug: chatcut-docs-mcp
artifact_total: 29
common:
- group: operate
  href: https://artifacts.apis.io/chatcut-io/rate-limits/chatcut-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/chatcut-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/chatcut-io/plans/chatcut-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/chatcut-io-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/chatcut-io/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: build
  href: https://artifacts.apis.io/chatcut-io/cli/chatcut-io-cli.yml
  title: ''
  type: CLI
  url: cli/chatcut-io-cli.yml
- group: operate
  href: https://artifacts.apis.io/chatcut-io/changelog/chatcut-io-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/chatcut-io-changelog.yml
- group: design
  href: https://artifacts.apis.io/chatcut-io/conventions/chatcut-io-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/chatcut-io-conventions.yml
- group: design
  href: https://artifacts.apis.io/chatcut-io/conventions/chatcut-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/chatcut-io-conventions.yml
- group: auth
  title: ''
  type: Security
  url: https://github.com/ChatCut-Inc/agent-plugin/blob/HEAD/SECURITY.md
- group: auth
  href: https://artifacts.apis.io/chatcut-io/security/chatcut-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/chatcut-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/chatcut-io/scopes/chatcut-io-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/chatcut-io-scopes.yml
- group: design
  href: https://artifacts.apis.io/chatcut-io/lifecycle/chatcut-io-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/chatcut-io-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/chatcut-io/conformance/chatcut-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/chatcut-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/chatcut-io/llms/chatcut-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/chatcut-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/chatcut-io/well-known/chatcut-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/chatcut-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/chatcut-io/hosts/chatcut-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/chatcut-io-hosts.yml
- group: build
  href: https://artifacts.apis.io/chatcut-io/integrations/chatcut-io-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/chatcut-io-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/chatcut-io/vendors/chatcut-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/chatcut-io-vendors.yml
- group: build
  href: https://artifacts.apis.io/chatcut-io/packages/chatcut-io-packages.yml
  title: ''
  type: SDKs
  url: packages/chatcut-io-packages.yml
- group: build
  href: https://artifacts.apis.io/chatcut-io/packages/chatcut-io-packages.yml
  title: ''
  type: Packages
  url: packages/chatcut-io-packages.yml
- group: auth
  href: https://artifacts.apis.io/chatcut-io/security/chatcut-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/chatcut-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://chatcut.io/
- group: docs
  title: ''
  type: Documentation
  url: https://chatcut.io/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://chatcut.io/docs/quickstart
- group: company
  title: ''
  type: Blog
  url: https://chatcut.io/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://chatcut.io/docs/changelog
- group: commercial
  title: ''
  type: Pricing
  url: https://chatcut.io/pricing
- group: start
  title: ''
  type: Login
  url: https://app.chatcut.io/
- group: start
  title: ''
  type: SignUp
  url: https://app.chatcut.io/authenticate?redirect=%2Feditor%2Fnew&intent=signup
- group: commercial
  title: ''
  type: TermsOfService
  url: https://chatcut.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://chatcut.io/privacy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/ChatCut-Inc
- group: operate
  title: ''
  type: Support
  url: https://chatcut.io/contact
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://chatcut.io/privacy
created: '2026-12-24'
description: ChatCut (ChatCut Inc.) is an AI video editor in which an agent edits a real, editable multi-track timeline from plain-language requests, available as a web app, a native Desktop app for macOS, Windows and Linux, and agent plugins. Developers and AI agents reach it through a hosted, OAuth-protected MCP server at api.chatcut.io, a local MCP server built into ChatCut Desktop (bridged by the @chatcut/cli stdio command), and a public read-only documentation MCP server, alongside provider-published agent skills for Claude Code, Codex, Cursor and other hosts.
image: https://chatcut.io/chatcut-og-image.png
layout: provider
mcp_servers:
- description: Remote MCP server at api.chatcut.io over streamable HTTP requiring OAuth; 47 tools listed.
  name: ChatCut MCP Server
  slug: chatcut
modified: '2026-12-24'
name: ChatCut
nav: Providers
network: true
overview: 'ChatCut is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Video Editing, Video Generation, and MCP.


  ChatCut''s developer surface includes CLI, changelog, documentation, getting-started guide, engineering blog, pricing, signup flow, and 26 more developer resources.'
plans:
- name: ChatCut Plans Pricing
  plan_count: 7
  slug: chatcut-io-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 6
  name: ChatCut Rate Limits
  slug: chatcut-io-rate-limits
scopes:
- name: ChatCut Scopes
  scope_count: 4
  slug: chatcut-io-scopes
  summary_line: 4 scopes
score:
  band: developing
  composite: 45.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.28
      facet: regulatory
      mean: 17.9
      score: 39.8
      weight: 0.15
    base: 42.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.29
  coverage:
    artifact_dirs: 19
    catalog_earned: 61.0
    catalog_earned_first_party: 24.0
    catalog_gap: 54.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 62.8
    discoverability: 75.0
    operational_transparency: 57.1
  provenance:
    conformance: first-party
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 39.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: ChatCut Authentication
  slug: chatcut-io-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: ChatCut Domain Security
  slug: chatcut-io-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: ChatCut Vulnerability Disclosure
  slug: chatcut-io-vulnerability-disclosure
  summary_line: contact published
skill_count: 20
skills:
- name: asset-import
  slug: chatcut-io-asset-import
  url: https://artifacts.apis.io/chatcut-io/skills/chatcut-io-asset-import.md
- name: chatcut-plugin-basics
  slug: chatcut-io-chatcut-plugin-basics
  url: https://artifacts.apis.io/chatcut-io/skills/chatcut-io-chatcut-plugin-basics.md
- name: create-motion-graphics
  slug: chatcut-io-create-motion-graphics
  url: https://artifacts.apis.io/chatcut-io/skills/chatcut-io-create-motion-graphics.md
- name: digital-human
  slug: chatcut-io-digital-human
  url: https://artifacts.apis.io/chatcut-io/skills/chatcut-io-digital-human.md
- name: export
  slug: chatcut-io-export
  url: https://artifacts.apis.io/chatcut-io/skills/chatcut-io-export.md
- name: get-started
  slug: chatcut-io-get-started
  url: https://artifacts.apis.io/chatcut-io/skills/chatcut-io-get-started.md
- name: known-errors
  slug: chatcut-io-known-errors
  url: https://artifacts.apis.io/chatcut-io/skills/chatcut-io-known-errors.md
- name: multicam-sync
  slug: chatcut-io-multicam-sync
  url: https://artifacts.apis.io/chatcut-io/skills/chatcut-io-multicam-sync.md
- name: music
  slug: chatcut-io-music
  url: https://artifacts.apis.io/chatcut-io/skills/chatcut-io-music.md
- name: product-help
  slug: chatcut-io-product-help
  url: https://artifacts.apis.io/chatcut-io/skills/chatcut-io-product-help.md
- name: shader-gen
  slug: chatcut-io-shader-gen
  url: https://artifacts.apis.io/chatcut-io/skills/chatcut-io-shader-gen.md
- name: talking-head-guide
  slug: chatcut-io-talking-head-guide
  url: https://artifacts.apis.io/chatcut-io/skills/chatcut-io-talking-head-guide.md
- name: transcription
  slug: chatcut-io-transcription
  url: https://artifacts.apis.io/chatcut-io/skills/chatcut-io-transcription.md
- name: verification
  slug: chatcut-io-verification
  url: https://artifacts.apis.io/chatcut-io/skills/chatcut-io-verification.md
- name: video-gen
  slug: chatcut-io-video-gen
  url: https://artifacts.apis.io/chatcut-io/skills/chatcut-io-video-gen.md
- name: video-remake
  slug: chatcut-io-video-remake
  url: https://artifacts.apis.io/chatcut-io/skills/chatcut-io-video-remake.md
- name: video-translation
  slug: chatcut-io-video-translation
  url: https://artifacts.apis.io/chatcut-io/skills/chatcut-io-video-translation.md
- name: visual-analysis
  slug: chatcut-io-visual-analysis
  url: https://artifacts.apis.io/chatcut-io/skills/chatcut-io-visual-analysis.md
- name: voice
  slug: chatcut-io-voice
  url: https://artifacts.apis.io/chatcut-io/skills/chatcut-io-voice.md
- name: widget-forms
  slug: chatcut-io-widget-forms
  url: https://artifacts.apis.io/chatcut-io/skills/chatcut-io-widget-forms.md
slug: chatcut-io
tags:
- Company
- Artificial Intelligence
- Video Editing
- Video Generation
- MCP
- Agents
- Media
- Captions
website: https://chatcut.io/
---
