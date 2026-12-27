---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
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
    mcp_registry_listing: na
    mcp_server: false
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
  score: 18.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: SpeakPen provides an API for transcription and note management, as described on the website.
  name: SpeakPen API
  slug: speakpen-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/speakpen-app/llms/speakpen-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/speakpen-app-llms.txt
- group: agent
  href: https://artifacts.apis.io/speakpen-app/well-known/speakpen-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/speakpen-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/speakpen-app/hosts/speakpen-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/speakpen-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/speakpen-app/vendors/speakpen-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/speakpen-app-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://speakpen.app/login
- group: auth
  href: https://artifacts.apis.io/speakpen-app/security/speakpen-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/speakpen-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://speakpen.app/
- group: company
  title: ''
  type: Blog
  url: https://speakpen.app/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://speakpen.app/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://speakpen.app/privacy
coverage:
  checked: '2026-11-25'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found on the API host or documentation pages.
  evidence:
  - status: 0
    url: https://api.speakpen.app/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-25'
description: SpeakPen is an AI-powered voice note transcription service that converts spoken recordings into searchable text notes, integrates with Obsidian for personal knowledge management, and offers features like automatic summarization, action item extraction, and multi-language support. Users can record thoughts on iOS or Android, sync them to the web, and leverage AI tools to organize and retrieve information efficiently, catering to professionals, students, and anyone looking to capture ideas on the go.
image: https://speakpen.app/og-image.png?v=3
layout: provider
modified: '2026-11-25'
name: SpeakPen
nav: Providers
network: true
overview: 'SpeakPen is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Voice, Transcription, and Productivity.


  SpeakPen''s developer surface includes engineering blog and 9 more developer resources.'
random_paper: 21
score:
  band: emerging
  composite: 12.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 12.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.45
  coverage:
    artifact_dirs: 10
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.4
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: SpeakPen Domain Security
  slug: speakpen-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: speakpen-app
tags:
- Company
- Artificial Intelligence
- Voice
- Transcription
- Productivity
website: https://speakpen.app/
---
