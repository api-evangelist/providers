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
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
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
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 51.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: transcript-yt-com Agentic Access
  operation_count: 18
  slug: transcript-yt-com-agentic-access
  summary_line: 18 operations · 2 acting
api_count: 1
apis:
- baseURL: https://transcript-yt.com
  baseurl_source: declared
  description: The Languages API from transcript-yt-com — 1 operation(s) for languages.
  name: transcript-yt-com Languages API
  phrasing_intents:
  - id: listLanguages
    intent: List caption tracks for a video
    question: Which caption tracks are available for a YouTube video?
  phrasing_ops: 1
  slug: transcript-yt-com-languages-api
- baseURL: https://transcript-yt.com
  baseurl_source: declared
  description: The Playlist API from transcript-yt-com — 1 operation(s) for playlist.
  name: transcript-yt-com Playlist API
  phrasing_intents:
  - id: getPlaylist
    intent: List the videos in a playlist or channel
    question: How do I get the videos in a YouTube playlist?
  phrasing_ops: 1
  slug: transcript-yt-com-playlist-api
- baseURL: https://transcript-yt.com
  baseurl_source: declared
  description: The Search API from transcript-yt-com — 1 operation(s) for search.
  name: transcript-yt-com Search API
  phrasing_intents:
  - id: searchYoutube
    intent: Search YouTube videos
    question: How do I find videos on YouTube with a keyword?
  phrasing_ops: 1
  slug: transcript-yt-com-search-api
- baseURL: https://transcript-yt.com
  baseurl_source: declared
  description: The Summary API from transcript-yt-com — 1 operation(s) for summary.
  name: transcript-yt-com Summary API
  phrasing_intents:
  - id: getSummary
    intent: Summarize a YouTube video from a URL
    question: Can I get a summary of a YouTube video by pasting its URL?
  - id: postSummary
    intent: Summarize a YouTube video from a JSON body
    question: Can I send the video URL in a JSON body instead of the query string?
  phrasing_ops: 2
  slug: transcript-yt-com-summary-api
- baseURL: https://transcript-yt.com
  baseurl_source: declared
  description: The Transcript API from transcript-yt-com — 1 operation(s) for transcript.
  name: transcript-yt-com Transcript API
  phrasing_intents:
  - id: getTranscript
    intent: Get a YouTube video transcript
    question: How do I get the transcript of a public YouTube video?
  - id: postTranscript
    intent: Get a YouTube video transcript from a JSON body
    question: Can I send the YouTube video URL in a JSON body to get its transcript?
  phrasing_ops: 2
  slug: transcript-yt-com-transcript-api
- baseURL: https://transcript-yt.com
  baseurl_source: declared
  description: The Transcripts API from transcript-yt-com — 1 operation(s) for transcripts.
  name: transcript-yt-com Transcripts API
  phrasing_intents:
  - id: postTranscripts
    intent: Get transcripts for many videos at once
    question: Can I get transcripts for a whole playlist in one request?
  phrasing_ops: 1
  slug: transcript-yt-com-transcripts-api
- baseURL: https://transcript-yt.com
  baseurl_source: declared
  description: The Usage API from transcript-yt-com — 1 operation(s) for usage.
  name: transcript-yt-com Usage API
  phrasing_intents:
  - id: getUsage
    intent: Check my plan and remaining credits
    question: How many credits do I have left on my plan?
  phrasing_ops: 1
  slug: transcript-yt-com-usage-api
artifact_total: 18
common:
- group: other
  href: https://artifacts.apis.io/transcript-yt-com/capabilities/transcript-yt-com-capability-edges.yml
  title: transcript-yt-com Business Capability Map
  type: CapabilityMap
  url: capabilities/transcript-yt-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/transcript-yt-com/agentic-access/transcript-yt-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/transcript-yt-com-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/transcript-yt-com/rules/transcript-yt-com-rules.yml
  title: ''
  type: Spectral
  url: rules/transcript-yt-com-rules.yml
- group: design
  href: https://artifacts.apis.io/transcript-yt-com/json-ld/transcript-yt-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/transcript-yt-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/transcript-yt-com/vocabulary/transcript-yt-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/transcript-yt-com-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/transcript-yt-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/transcript-yt-com/data-model/transcript-yt-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/transcript-yt-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/transcript-yt-com/authentication/transcript-yt-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/transcript-yt-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/transcript-yt-com/errors/transcript-yt-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/transcript-yt-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/transcript-yt-com/conformance/transcript-yt-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/transcript-yt-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/transcript-yt-com/llms/transcript-yt-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/transcript-yt-com-llms.txt
- group: other
  href: https://artifacts.apis.io/transcript-yt-com/hosts/transcript-yt-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/transcript-yt-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/transcript-yt-com/vendors/transcript-yt-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/transcript-yt-com-vendors.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://transcript-yt.com/status
- group: operate
  title: ''
  type: ChangeLog
  url: https://transcript-yt.com/changelog
- group: auth
  href: https://artifacts.apis.io/transcript-yt-com/security/transcript-yt-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/transcript-yt-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://transcript-yt.com/
- group: docs
  title: ''
  type: Documentation
  url: https://transcript-yt.com/docs
- group: docs
  title: ''
  type: APIReference
  url: https://transcript-yt.com/api
- group: operate
  title: ''
  type: Support
  url: https://transcript-yt.com/contact
- group: company
  title: ''
  type: Blog
  url: https://transcript-yt.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://transcript-yt.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://transcript-yt.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://transcript-yt.com/privacy
- group: start
  title: ''
  type: SignUp
  url: https://transcript-yt.com/login
- group: commercial
  href: https://artifacts.apis.io/transcript-yt-com/terms/transcript-yt-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/transcript-yt-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/transcript-yt-com/privacy/transcript-yt-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/transcript-yt-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/transcript-yt-com/eligibility/transcript-yt-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/transcript-yt-com-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/transcript-yt-com/data-license/transcript-yt-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/transcript-yt-com-data-license.yml
created: '2026-10-31'
description: TranscriptYT provides the cheapest YouTube transcript API and MCP server, offering JSON, plain text, SRT, and VTT formats in over 150 languages. Users can retrieve transcripts from any public YouTube video via a simple GET request, with a free tier of 100 transcripts and pricing starting at $1.58 per 1,000 transcripts. The service includes a developer portal, comprehensive documentation, and tools for quick integration.
image: https://transcript-yt.com/opengraph-image
json_schemas:
- name: Error
  property_count: 1
  slug: transcript-yt-com-error
- name: Summary
  property_count: 8
  slug: transcript-yt-com-summary
- name: Transcript
  property_count: 12
  slug: transcript-yt-com-transcript
jsonld:
- class_count: 5
  name: Transcript Yt Com Context
  property_count: 25
  slug: transcript-yt-com-context
layout: provider
modified: '2026-10-31'
name: transcript-yt-com
nav: Providers
network: true
overview: 'transcript-yt-com publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Languages API, Playlist API, Search API, and 4 more. Tagged areas include Company, YouTube, Transcript, and MCP.


  The transcript-yt-com catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  transcript-yt-com''s developer surface includes authentication, changelog, documentation, API reference, support, engineering blog, pricing, and 22 more developer resources.'
random_paper: 24
rate_limits:
- limit_count: 0
  name: transcript-yt-com Rate Limits
  slug: transcript-yt-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 58
  extends:
  - spectral:oas
  name: transcript-yt-com API Rules
  rule_count: 17
  severity_counts:
    error: 16
    hint: 0
    info: 1
    warn: 0
  slug: transcript-yt-com-rules
score:
  band: developing
  composite: 49.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.38
      facet: regulatory
      mean: 15.1
      score: 17.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 49.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.49
  coverage:
    artifact_dirs: 33
    catalog_earned: 57.0
    catalog_earned_first_party: 0.0
    catalog_gap: 58.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 19.7
    contract_quality: 74.7
    developer_ergonomics: 41.2
    discoverability: 64.3
    operational_transparency: 33.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 49.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/transcript-yt-com/transcript-yt-com-2026-11-03T145021.png
security:
- kind: authentication
  name: transcript-yt-com Authentication
  slug: transcript-yt-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: transcript-yt-com Domain Security
  slug: transcript-yt-com-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 2
skills:
- name: get-transcript
  slug: get-transcript
  url: https://artifacts.apis.io/transcript-yt-com/skills/get-transcript.md
- name: post-transcript
  slug: post-transcript
  url: https://artifacts.apis.io/transcript-yt-com/skills/post-transcript.md
slug: transcript-yt-com
tags:
- Company
- YouTube
- Transcript
- MCP
website: https://transcript-yt.com/
---
