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
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: true
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 27.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Read-only public facts about GingerLive livestream advertising.
  name: GingerLive Public API
  slug: gingerlive-public-api
- baseURL: https://gingerlive.io
  baseurl_source: declared
  description: Read-only HTTP API for GingerLive. Returns the same public company facts, ad formats, network stats, campaign case studies, and streamer-program information as the GingerLive MCP server.
  name: GingerLive public API API
  slug: gingerlive-public-api-api
artifact_total: 11
common:
- group: design
  href: https://artifacts.apis.io/gingerlive-io/rules/gingerlive-io-rules.yml
  title: ''
  type: Spectral
  url: rules/gingerlive-io-rules.yml
- group: design
  href: https://artifacts.apis.io/gingerlive-io/json-ld/gingerlive-io-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/gingerlive-io-context.jsonld
- group: design
  href: https://artifacts.apis.io/gingerlive-io/vocabulary/gingerlive-io-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/gingerlive-io-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/gingerlive-io/conformance/gingerlive-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/gingerlive-io-conformance.yml
- group: design
  href: https://artifacts.apis.io/gingerlive-io/data-model/gingerlive-io-data-model.yml
  title: ''
  type: DataModel
  url: data-model/gingerlive-io-data-model.yml
- group: design
  href: https://artifacts.apis.io/gingerlive-io/errors/gingerlive-io-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/gingerlive-io-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/gingerlive-io/llms/gingerlive-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gingerlive-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/gingerlive-io/well-known/gingerlive-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/gingerlive-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/gingerlive-io/hosts/gingerlive-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gingerlive-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/gingerlive-io/vendors/gingerlive-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/gingerlive-io-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://gingerlive.io/streamer/login/
- group: company
  title: ''
  type: Blog
  url: https://gingerlive.io/tr/blog/
- group: auth
  href: https://artifacts.apis.io/gingerlive-io/security/gingerlive-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gingerlive-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gingerlive.io/
- group: docs
  title: ''
  type: Documentation
  url: https://gingerlive.io/developers/
- group: operate
  title: ''
  type: Support
  url: https://gingerlive.io/contact/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://gingerlive.io/documents/en/streamers/Privacy-Policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://gingerlive.io/documents/en/streamers/Terms-And-Conditions/
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://gingerlive.io/.well-known/agent-skills/index.json
created: '2026-11-10'
description: GingerLive is a livestream advertising platform that connects brands with over 1,000 streamers on Twitch, Kick, YouTube and TikTok. Using its Streamsense AI, it places non‑intrusive in‑stream ads at the right moment, helping brands reach Gen Z while streamers earn revenue. Founded in 2023 in Istanbul, the company focuses on AI‑driven ad experiences, esports sponsorship, and real‑time ad formats.
image: https://gingerlive.io/Assets/Icons/GingerLiveIcons/ogCard.png
json_schemas:
- name: AdFormatsResponse
  property_count: 2
  slug: gingerlive-io-ad-formats-response
- name: CaseStudyList
  property_count: 1
  slug: gingerlive-io-case-study-list
- name: CaseStudy
  property_count: 5
  slug: gingerlive-io-case-study
- name: CompanyOverview
  property_count: 10
  slug: gingerlive-io-company-overview
- name: NetworkStatsResponse
  property_count: 2
  slug: gingerlive-io-network-stats-response
- name: StreamerProgram
  property_count: 5
  slug: gingerlive-io-streamer-program
jsonld:
- class_count: 8
  name: Gingerlive Io Context
  property_count: 30
  slug: gingerlive-io-context
layout: provider
modified: '2026-11-10'
name: GingerLive
nav: Providers
network: true
overview: 'GingerLive publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including public API API, and 1 more. Tagged areas include Company, Livestream Advertising, Artificial Intelligence, Brands, and Streamers.


  The GingerLive catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  GingerLive''s developer surface includes engineering blog, documentation, support, and 16 more developer resources.'
random_paper: 9
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: GingerLive API Rules
  rule_count: 57
  severity_counts:
    error: 54
    hint: 0
    info: 1
    warn: 2
  slug: gingerlive-io-rules
score:
  band: thin
  composite: 37.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    base: 37.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.67
  coverage:
    artifact_dirs: 21
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 66.8
    developer_ergonomics: 22.6
    discoverability: 83.9
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 37.7
  provenance:
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/gingerlive-io/gingerlive-io-2026-12-08T212400.png
security:
- kind: domain-security
  name: GingerLive Domain Security
  slug: gingerlive-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: gingerlive-io
tags:
- Company
- Livestream Advertising
- Artificial Intelligence
- Brands
- Streamers
website: https://gingerlive.io/
---
