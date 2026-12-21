---
access_model:
  confidence: high
  label: Self-Service
  onboarding: unknown
  pricing: unknown
  public: true
  source:
  - https://api.voygr.tech/checkout
  - https://api.voygr.tech/checkout/packs
  - https://api.voygr.tech/docs
  trial: true
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: three_quarters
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
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    protected_resource_metadata: verified
    rate_limit_signal: documented
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: served
    usage_api: true
    well_known_catalog: false
  schema_version: '0.2'
  score: 60.1
  scored_at: '2026-12-20'
api_count: 1
apis:
- baseURL: https://api.voygr.tech
  baseurl_source: declared
  description: Programmatic outbound phone calls executed by an AI voice agent. Submit a task either as a plain-language brief or as a structured intent plus slots (inquiry, info_gathering, issue_resolution, booking
  name: Voygr Calls API
  phrasing_intents:
  - id: create_call
    intent: Place an outbound AI phone call
    question: How do I get an AI agent to call a customer?
  - id: list_calls
    intent: List my outbound calls
    question: What outbound calls have I placed recently?
  - id: get_call
    intent: Get a call's full details
    question: What happened during a specific call, including the full transcript?
  - id: answer_call
    intent: Answer a mid-call question
    question: How do I answer a question the agent asked during a call?
  - id: get_call_events
    intent: Poll a call's event log
    question: Can I read the event log of a call as server-sent events?
  - id: get_transcript_merged
    intent: Get a call's merged post-call transcript
    question: What does the post-call merged transcript contain that the live transcript doesn't?
  - id: rebuild_transcript_merged
    intent: Rebuild a call's merged transcript
    question: Why would a call's merged transcript be missing or stale?
  - id: cancel_call
    intent: Cancel a queued or active call
    question: Can I cancel a call that is still queued or in progress?
  phrasing_ops: 11
  slug: voygr-calls-api
- description: Business existence and operating-status validation. POST /v1/business-status takes a business name and a full street address and returns existence_status (exists, not_exists, uncertain) and open_close
  name: Voygr Business Validation API
  slug: voygr-business-validation-api
- baseURL: https://api.voygr.tech
  baseurl_source: declared
  description: The core API from VOYGR — 2 operation(s) for core.
  name: VOYGR Core API
  phrasing_intents:
  - id: health_check_health_get
    intent: Check the API server health
    question: Is the Voygr API server up and running?
  - id: get_usage_v1_usage_get
    intent: Check API usage and quota
    question: How much of my API quota have I used?
  phrasing_ops: 2
  slug: voygr-core-api
artifact_total: 10
common:
- group: agent
  href: https://artifacts.apis.io/voygr/mcp/voygr-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/voygr-hosted-mcp.yml
- group: company
  title: ''
  type: Blog
  url: https://voygr.tech/blog/
- group: commercial
  title: Apache-2.0
  type: License
  url: https://github.com/voygr-tech/dev-tools/blob/main/LICENSE
- group: company
  title: ''
  type: Website
  url: https://voygr.tech/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.voygr.tech/docs
- group: docs
  title: ''
  type: Documentation
  url: https://api.voygr.tech/docs
- group: docs
  title: ''
  type: APIReference
  url: https://api.voygr.tech/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://github.com/voygr-tech/callwright-skill#readme
- group: start
  title: ''
  type: SignUp
  url: https://api.voygr.tech/checkout
- group: commercial
  title: ''
  type: Pricing
  url: https://api.voygr.tech/checkout
- group: commercial
  href: https://artifacts.apis.io/voygr/plans/voygr-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/voygr-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/voygr/rate-limits/voygr-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/voygr-rate-limits.yml
- group: operate
  title: ''
  type: Support
  url: mailto:support@voygr.tech
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/voygr-tech
- group: build
  href: https://artifacts.apis.io/voygr/packages/voygr-packages.yml
  title: ''
  type: SDKs
  url: packages/voygr-packages.yml
- group: build
  href: https://artifacts.apis.io/voygr/packages/voygr-packages.yml
  title: ''
  type: Packages
  url: packages/voygr-packages.yml
- group: build
  href: https://artifacts.apis.io/voygr/cli/voygr-cli.yml
  title: ''
  type: CLI
  url: cli/voygr-cli.yml
- group: agent
  href: https://artifacts.apis.io/voygr/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/voygr/llms/voygr-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/voygr-llms.txt
- group: design
  href: https://artifacts.apis.io/voygr/lifecycle/voygr-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/voygr-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/voygr/conformance/voygr-conformance.yml
  title: ''
  type: Conformance
  url: conformance/voygr-conformance.yml
- group: auth
  href: https://artifacts.apis.io/voygr/security/voygr-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/voygr-domain-security.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://voygr.tech/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://voygr.tech/terms
- group: commercial
  title: ''
  type: TermsOfService
  url: https://voygr.tech/terms-api
- group: commercial
  href: https://artifacts.apis.io/voygr/terms/voygr-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/voygr-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/voygr/privacy/voygr-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/voygr-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/voygr/eligibility/voygr-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/voygr-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/voygr/ai-preferences/voygr-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/voygr-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/voygr/data-license/voygr-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/voygr-data-license.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/voygr-tech/placecall
created: '2026-07-17'
description: VOYGR provides real-world place intelligence for AI apps and agents, delivering continuous location and point-of-interest (POI) data validation and enrichment. Its Location Freshness Validation confirms historical existence and current operating status, detecting relocations, rebrands, and closures across multiple attributes with up to 99.62% validation precision and configurable decision thresholds. Its Location Data Enrichment populates and continuously enriches place records from web, social, authoritative, and other sources, spanning foundational attributes (address, contacts, web presence), operating data (hours, menus, prices), and fresh context (articles, reviews, news, events). Two APIs are public and self-serve. The Voygr Calls API (api.voygr.tech) places real outbound phone calls with an AI voice agent — submit a task, the agent dials, conducts the conversation, and returns a structured outcome with a full transcript — which is how VOYGR reaches the businesses that
  have a phone but no API. The Voygr Business Validation API (dev.voygr.tech) returns existence and open/closed status for a business name and address. Both authenticate with an X-API-Key header, share one prepaid credit balance, and issue keys self-serve by email. VOYGR is a Y Combinator (Winter 2026) and SNR.VC backed seed-stage company based in San Francisco, founded by Vlad Baskakov (CEO, ex-Google Maps) and Yarik Markov (CTO, ex-Google/Meta/Apple ML). Its maps API goes beyond the 10-15 standard attributes of existing mapping providers. The location-data products themselves remain demo-gated on voygr.tech, but the calling and validation APIs are documented, priced, and reachable without a sales conversation.
finops:
- has_sources: true
  method: derived
  name: VOYGR Finops
  primary_unit: ''
  service_category: ''
  slug: voygr-finops
  template: true
image: https://framerusercontent.com/images/AwhsRnVKsS6stDyzf60Vzj7jew.png
layout: provider
modified: '2026-10-06'
name: VOYGR
nav: Providers
network: true
overview: 'VOYGR publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs, including Calls API, Core API, and 1 more. Tagged areas include Company, Location Intelligence, POI, Data Enrichment, and Data Validation.


  The VOYGR catalog on APIs.io includes 1 Spectral governance ruleset.


  VOYGR''s developer surface includes engineering blog, documentation, API reference, getting-started guide, signup flow, pricing, support, and 24 more developer resources.'
plans:
- name: VOYGR Plans Pricing
  plan_count: 4
  slug: voygr-plans-pricing
random_paper: 7
rate_limits:
- limit_count: 5
  name: VOYGR Rate Limits
  slug: voygr-rate-limits
rules:
- authorship: generated
  effective_rule_count: 86
  extends:
  - spectral:oas
  name: VOYGR API Rules
  rule_count: 45
  severity_counts:
    error: 40
    hint: 0
    info: 1
    warn: 4
  slug: voygr-rules
score:
  band: strong
  composite: 57.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.45
      facet: regulatory
      mean: 17.9
      score: 20.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 57.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.97
  coverage:
    artifact_dirs: 35
    catalog_earned: 65.5
    catalog_earned_first_party: 24.0
    catalog_gap: 49.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.4
  facets:
    access_clarity: 76.6
    contract_governance: 18.2
    contract_quality: 48.3
    developer_ergonomics: 79.1
    discoverability: 75.0
    operational_transparency: 33.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 56.6
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: first-party
    skills: first-party
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 20.9
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/voygr/voygr-2026-08-17T082827.png
security:
- kind: authentication
  name: VOYGR Authentication
  slug: voygr-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: VOYGR Domain Security
  slug: voygr-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
skill_count: 1
skills:
- name: callwright
  slug: voygr-callwright
slug: voygr
tags:
- Company
- Location Intelligence
- POI
- Data Enrichment
- Data Validation
- Geospatial
- Places
- AI Agents
- Agent Skills
- Voice AI
- Telephony
- Outbound Calls
- Business Validation
- Y Combinator
website: https://voygr.tech/
---
