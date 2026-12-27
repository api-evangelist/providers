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
  - authentication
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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 34.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Videos Temporales Agentic Access
  operation_count: 2
  slug: videostemporales-net-agentic-access
  summary_line: 2 operations · 1 acting
api_count: 1
apis:
- description: API para agentes de IA y automatizaciones que necesitan entregar un vídeo temporal a una persona.
  name: VideosTemporales Agent API
  slug: videostemporales-agent-api
- baseURL: https://api.videostemporales.net/v1
  baseurl_source: declared
  description: The Capabilities API from Videos Temporales — 1 operation(s) for capabilities.
  name: Videos Temporales Capabilities API
  slug: videostemporales-net-capabilities-api
- baseURL: https://api.videostemporales.net/v1
  baseurl_source: declared
  description: The Upload API from Videos Temporales — 1 operation(s) for upload.
  name: Videos Temporales Upload API
  slug: videostemporales-net-upload-api
artifact_total: 7
common:
- group: agent
  href: https://artifacts.apis.io/videostemporales-net/agentic-access/videostemporales-net-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/videostemporales-net-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/videostemporales-net/rules/videostemporales-net-rules.yml
  title: ''
  type: Spectral
  url: rules/videostemporales-net-rules.yml
- group: agent
  href: https://artifacts.apis.io/videostemporales-net/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/videostemporales-net/errors/videostemporales-net-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/videostemporales-net-problem-types.yml
- group: design
  href: https://artifacts.apis.io/videostemporales-net/conformance/videostemporales-net-conformance.yml
  title: ''
  type: Conformance
  url: conformance/videostemporales-net-conformance.yml
- group: agent
  href: https://artifacts.apis.io/videostemporales-net/llms/videostemporales-net-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/videostemporales-net-llms.txt
- group: agent
  href: https://artifacts.apis.io/videostemporales-net/well-known/videostemporales-net-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/videostemporales-net-well-known.yml
- group: other
  href: https://artifacts.apis.io/videostemporales-net/hosts/videostemporales-net-hosts.yml
  title: ''
  type: Hosts
  url: hosts/videostemporales-net-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://videostemporales.net/aviso-legal.html
- group: start
  title: ''
  type: SignUp
  url: https://videostemporales.net/register.php?lang=es
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://videostemporales.net/privacidad.html
- group: docs
  title: ''
  type: Documentation
  url: https://videostemporales.net/ru/guides/bag-v-video.html
- group: docs
  title: ''
  type: APIReference
  url: https://videostemporales.net/llms.txt
- group: auth
  href: https://artifacts.apis.io/videostemporales-net/authentication/videostemporales-net-authentication.yml
  title: ''
  type: Authentication
  url: authentication/videostemporales-net-authentication.yml
- group: auth
  href: https://artifacts.apis.io/videostemporales-net/security/videostemporales-net-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/videostemporales-net-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://videostemporales.net/
created: '2026-11-28'
description: Videos Temporales is a service that allows users to upload video files and share them via temporary links that expire automatically. The platform supports multiple languages, offers encrypted video protection, and provides features such as watermarking, download control, and optional recording of short video clips. Users can share videos without registration, with size limits up to 256 MB for standard uploads and 512 MB for TempClip recordings, supporting formats like MP4, WEBM, MOV, MKV, and OGV.
layout: provider
modified: '2026-11-28'
name: Videos Temporales
nav: Providers
network: true
overview: 'Videos Temporales publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs, including Capabilities API, Upload API, and 1 more. Tagged areas include Company.


  The Videos Temporales catalog on APIs.io includes 1 Spectral governance ruleset.


  Videos Temporales'' developer surface includes signup flow, documentation, API reference, authentication, and 12 more developer resources.'
random_paper: 26
rules:
- authorship: generated
  effective_rule_count: 76
  extends:
  - spectral:oas
  name: Videos Temporales API Rules
  rule_count: 35
  severity_counts:
    error: 33
    hint: 0
    info: 1
    warn: 1
  slug: videostemporales-net-rules
score:
  band: thin
  composite: 33.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 15.1
      score: 18.7
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 33.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.79
  coverage:
    artifact_dirs: 16
    catalog_earned: 34.5
    catalog_earned_first_party: 0.0
    catalog_gap: 80.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 18.2
    contract_quality: 53.3
    developer_ergonomics: 34.2
    discoverability: 60.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 33.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Videos Temporales Authentication
  slug: videostemporales-net-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Videos Temporales Domain Security
  slug: videostemporales-net-domain-security
  summary_line: TLSv1.3 · DMARC
slug: videostemporales-net
tags:
- Company
website: https://videostemporales.net/
---
