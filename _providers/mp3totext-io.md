---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.6
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/mp3totext-io/plans/mp3totext-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/mp3totext-io-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/mp3totext-io/security/mp3totext-io-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/mp3totext-io-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/mp3totext-io/llms/mp3totext-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mp3totext-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/mp3totext-io/mcp/mp3totext-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/mp3totext-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/mp3totext-io/well-known/mp3totext-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/mp3totext-io-security.txt
- group: agent
  href: https://artifacts.apis.io/mp3totext-io/well-known/mp3totext-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mp3totext-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/mp3totext-io/hosts/mp3totext-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/mp3totext-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/mp3totext-io/vendors/mp3totext-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/mp3totext-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/mp3totext-io/security/mp3totext-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/mp3totext-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/mp3totext-io/security/mp3totext-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mp3totext-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://mp3totext.io/
- group: commercial
  title: ''
  type: Pricing
  url: https://mp3totext.io/pricing
- group: company
  title: ''
  type: Blog
  url: https://mp3totext.io/blog
- group: start
  title: ''
  type: SignUp
  url: https://mp3totext.io/signup
- group: start
  title: ''
  type: Login
  url: https://mp3totext.io/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://mp3totext.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://mp3totext.io/privacy
- group: operate
  title: ''
  type: Support
  url: mailto:support@mp3totext.io
- group: agent
  title: ''
  type: LLMsTxt
  url: https://mp3totext.io/llms.txt
created: '2026-12-25'
description: MP3ToText (mp3totext.io) is a browser-based, AI-powered SaaS tool for converting MP3 and other audio and video files (WAV, M4A, FLAC, OGG, Opus, MP4, MOV, WebM) to text. It produces searchable transcripts with timestamps, speaker labels, summaries and mind maps, exports to formats such as TXT, Markdown, SRT and PDF, and supports transcription in many languages for podcasts, interviews, meetings and lectures. It was surfaced via the MCP registry entry "Audio Transcription MCP" (io.github.cykk/audio-transcription-mcp), which lists mp3totext.io as its website; that server's README describes MP3ToText as a related product and states the MCP server runs independently and does not use the MP3ToText service. The site publishes no public API documentation.
image: https://mp3totext.io/og-image.png
layout: provider
mcp_servers:
- description: MCP server; 1 tool listed.
  name: Audio Transcription MCP
  slug: audio-transcription-mcp
modified: '2026-12-25'
name: MP3ToText
nav: Providers
network: true
overview: 'MP3ToText is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Transcription, Speech-to-Text, Audio, and Artificial Intelligence.


  MP3ToText''s developer surface includes pricing, engineering blog, signup flow, support, and 15 more developer resources.'
plans:
- name: MP3ToText Plans Pricing
  plan_count: 4
  slug: mp3totext-io-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 0
  name: MP3ToText Rate Limits
  slug: mp3totext-io-rate-limits
score:
  band: emerging
  composite: 22.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.63
      facet: regulatory
      mean: 15.1
      score: 19.3
      weight: 0.15
    base: 21.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.11
  coverage:
    artifact_dirs: 11
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 65.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: third-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: MP3ToText Domain Security
  slug: mp3totext-io-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: MP3ToText Vulnerability Disclosure
  slug: mp3totext-io-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: mp3totext-io
tags:
- Company
- Transcription
- Speech-to-Text
- Audio
- Artificial Intelligence
- Subtitles
- MCP
website: https://mp3totext.io/
---
