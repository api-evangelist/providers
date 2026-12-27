---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: hosted
    mcp_server: documented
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 40.7
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API for Whisper Memos providing voice memo recording, transcription, and email summary features.
  name: Whisper Memos API
  slug: whisper-memos-api
- baseURL: https://whispermemos.com
  baseurl_source: declared
  description: Whisper Memos API as documented publicly. Contract generated from the documentation by API Evangelist (2026-11-28); not the provider's own document.
  name: Whisper Memos API
  slug: whispermemos-com-api
artifact_total: 11
common:
- group: commercial
  href: https://artifacts.apis.io/whispermemos-com/plans/whispermemos-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/whispermemos-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/whispermemos-com/rules/whispermemos-com-rules.yml
  title: ''
  type: Spectral
  url: rules/whispermemos-com-rules.yml
- group: design
  href: https://artifacts.apis.io/whispermemos-com/json-ld/whispermemos-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/whispermemos-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/whispermemos-com/vocabulary/whispermemos-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/whispermemos-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/whispermemos-com/data-model/whispermemos-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/whispermemos-com-data-model.yml
- group: operate
  href: https://artifacts.apis.io/whispermemos-com/changelog/whispermemos-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/whispermemos-com-changelog.yml
- group: auth
  href: https://artifacts.apis.io/whispermemos-com/authentication/whispermemos-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/whispermemos-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/whispermemos-com/conformance/whispermemos-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/whispermemos-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/whispermemos-com/llms/whispermemos-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/whispermemos-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/whispermemos-com/mcp/whispermemos-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/whispermemos-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/whispermemos-com/well-known/whispermemos-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/whispermemos-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/whispermemos-com/hosts/whispermemos-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/whispermemos-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/whispermemos-com/vendors/whispermemos-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/whispermemos-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://whispermemos.com/page/terms-of-use
- group: operate
  title: ''
  type: Support
  url: https://whispermemos.com/page/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://whispermemos.com/page/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://whispermemos.com/landing/pricing
- group: operate
  title: ''
  type: ChangeLog
  url: https://whispermemos.com/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://whispermemos.com/kb/getting-started/welcome
- group: docs
  title: ''
  type: Documentation
  url: https://docs.whispermemos.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/whispermemos
- group: auth
  href: https://artifacts.apis.io/whispermemos-com/security/whispermemos-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/whispermemos-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://whispermemos.com/
coverage:
  checked: '2026-11-28'
  detail: Documentation site is a JavaScript-rendered Nextra site with no machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://docs.whispermemos.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-28'
description: Whisper Memos is an AI-powered voice recorder app for iPhone and Apple Watch that captures audio memos, transcribes them, and delivers formatted email summaries. Users can record hands‑free via watch complications, lock‑screen widgets, or Siri shortcuts, customize AI summary prompts, and integrate results with tools like Notion, Trello, and Drafts. The service emphasizes privacy, storing data only as long as needed, and offers a private mode that auto‑deletes transcripts after delivery.
image: https://whispermemos.com/social.jpg
json_schemas:
- name: PostZapierIntegrationsResponse
  property_count: 3
  slug: whispermemos-com-post-zapier-integrations-response
- name: PostZapierListRequest
  property_count: 1
  slug: whispermemos-com-post-zapier-list-request
- name: PostZapierListResponse
  property_count: 6
  slug: whispermemos-com-post-zapier-list-response
jsonld:
- class_count: 3
  name: Whispermemos Com Context
  property_count: 9
  slug: whispermemos-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at whispermemos.com requiring OAuth.
  name: Whisper Memos MCP Server
  slug: whispermemos-com-mcp-yml
modified: '2026-11-28'
name: Whisper Memos
nav: Providers
network: true
overview: 'Whisper Memos is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Voice recorder, Transcription, iOS App, Integration, and Meeting Notes.


  The Whisper Memos catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Whisper Memos'' developer surface includes changelog, authentication, support, pricing, getting-started guide, documentation, and 17 more developer resources.'
plans:
- name: Whisper Memos Plans Pricing
  plan_count: 2
  slug: whispermemos-com-plans-pricing
random_paper: 39
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: Whisper Memos API Rules
  rule_count: 46
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 1
  slug: whispermemos-com-rules
score:
  band: thin
  composite: 35.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 34.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.7
  coverage:
    artifact_dirs: 20
    catalog_earned: 59.8
    catalog_earned_first_party: 8.0
    catalog_gap: 55.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 25.0
    developer_ergonomics: 37.2
    discoverability: 76.7
    operational_transparency: 19.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 35.7
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Whisper Memos Authentication
  slug: whispermemos-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Whisper Memos Domain Security
  slug: whispermemos-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: whispermemos-com
tags:
- Voice recorder
- Transcription
- iOS App
- Integration
- Meeting Notes
- Audio Journaling
website: https://whispermemos.com/
---
