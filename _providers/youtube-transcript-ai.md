---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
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
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: listed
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: YouTube Transcript AI provides an MCP API for transcript extraction and AI features.
  name: YouTube Transcript AI API
  slug: youtube-transcript-ai-api
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/youtube-transcript-ai/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/youtube-transcript-ai/llms/youtube-transcript-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/youtube-transcript-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/youtube-transcript-ai/mcp/youtube-transcript-ai-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/youtube-transcript-ai-mcp.yml
- group: agent
  href: https://artifacts.apis.io/youtube-transcript-ai/well-known/youtube-transcript-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/youtube-transcript-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/youtube-transcript-ai/hosts/youtube-transcript-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/youtube-transcript-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/youtube-transcript-ai/vendors/youtube-transcript-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/youtube-transcript-ai-vendors.yml
- group: auth
  href: https://artifacts.apis.io/youtube-transcript-ai/security/youtube-transcript-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/youtube-transcript-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://youtube-transcript.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://youtube-transcript.ai/blog/
- group: docs
  title: ''
  type: APIReference
  url: https://youtube-transcript.ai/mcp
- group: operate
  title: ''
  type: Support
  url: https://youtube-transcript.ai/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://youtube-transcript.ai/terms
coverage:
  detail: Documentation pages are rendered via JavaScript and no machine‑readable spec is available.
  evidence:
  - status: 200
    url: https://youtube-transcript.ai/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-28'
description: YouTube Transcript AI provides a free, no‑sign‑up service that extracts full transcripts from any YouTube video and can translate them into multiple languages. Users simply paste a video URL and receive the text instantly, with options to generate AI‑powered summaries, flashcards, or quizzes. The platform also offers a Chrome extension for one‑click transcript extraction directly on YouTube pages. It targets researchers, students, and content creators needing quick access to video content without manual transcription.
image: https://youtube-transcript.ai/og-image.png
layout: provider
mcp_servers:
- description: Remote MCP server at youtube-transcript.ai requiring OAuth.
  name: YouTube Transcript AI MCP Server
  slug: youtube-transcript-ai-mcp-yml
modified: '2026-11-28'
name: YouTube Transcript AI
nav: Providers
network: true
overview: 'YouTube Transcript AI is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Transcript, YouTube, Artificial Intelligence, and Free.


  YouTube Transcript AI''s developer surface includes documentation, API reference, support, and 9 more developer resources.'
random_paper: 11
score:
  band: emerging
  composite: 13.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 13.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.15
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.2
    discoverability: 66.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.2
  provenance:
    mcp: first-party
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: YouTube Transcript AI Domain Security
  slug: youtube-transcript-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: youtube-transcript-ai
tags:
- Company
- Transcript
- YouTube
- Artificial Intelligence
- Free
- No Sign Up
website: https://youtube-transcript.ai/
---
