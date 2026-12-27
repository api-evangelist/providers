---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - scopes
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: half
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: true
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
    protected_resource_metadata: documented
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 41.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 1
  name: spoken-md Agentic Access
  operation_count: 10
  slug: spoken-md-agentic-access
  summary_line: 10 operations · 4 acting · 1 human-in-the-loop
api_count: 1
apis:
- description: Podcast transcripts as clean markdown. Built for AI agents.
  name: Podcast Transcripts API
  slug: podcast-transcripts-api
- baseURL: https://spoken.md
  baseurl_source: declared
  description: The Balance API from spoken-md, for balance.
  name: spoken-md Balance API
  phrasing_intents:
  - id: getBalance
    intent: Check credit balance and usage
    question: How many credits do I have left for podcast transcripts?
  phrasing_ops: 1
  slug: spoken-md-balance-api
- baseURL: https://spoken.md
  baseurl_source: declared
  description: The Buy API from spoken-md, for buy.
  name: spoken-md Buy API
  phrasing_intents:
  - id: buyCredits
    intent: Buy API credits
    question: How do I buy credits for the podcast transcript API?
  phrasing_ops: 1
  slug: spoken-md-buy-api
- baseURL: https://spoken.md
  baseurl_source: declared
  description: The Following API from spoken-md, for following.
  name: spoken-md Following API
  phrasing_intents:
  - id: listFollowing
    intent: List shows I follow
    question: Which podcasts am I following right now?
  - id: followPodcast
    intent: Follow a podcast
    question: How do I start getting transcripts for a new podcast?
  - id: unfollowPodcast
    intent: Stop following a podcast
    question: How do I stop following a podcast without muting it?
  phrasing_ops: 3
  slug: spoken-md-following-api
- baseURL: https://spoken.md
  baseurl_source: declared
  description: The New API from spoken-md, for new.
  name: spoken-md New API
  phrasing_intents:
  - id: listNew
    intent: See new episodes on followed shows
    question: What's new on the shows I follow?
  phrasing_ops: 1
  slug: spoken-md-new-api
- baseURL: https://spoken.md
  baseurl_source: declared
  description: The Podcasts API from spoken-md, for podcasts.
  name: spoken-md Podcasts API
  phrasing_intents:
  - id: listPodcastEpisodes
    intent: List a podcast's episodes
    question: What episodes does a podcast have in its back-catalog?
  phrasing_ops: 1
  slug: spoken-md-podcasts-api
- baseURL: https://spoken.md
  baseurl_source: declared
  description: The Search API from spoken-md, for search.
  name: spoken-md Search API
  phrasing_intents:
  - id: searchEpisodes
    intent: Find podcast episodes by text or URL
    question: How do I find a podcast episode by its transcript text?
  phrasing_ops: 1
  slug: spoken-md-search-api
- baseURL: https://spoken.md
  baseurl_source: declared
  description: The Top Up API from spoken-md, for top up.
  name: spoken-md Top Up API
  phrasing_intents:
  - id: topUpCredits
    intent: Buy more credits for an API key
    question: How do I buy more credits for my API key?
  phrasing_ops: 1
  slug: spoken-md-top-up-api
- baseURL: https://spoken.md
  baseurl_source: declared
  description: The Transcripts API from spoken-md, for transcripts.
  name: spoken-md Transcripts API
  phrasing_intents:
  - id: getTranscript
    intent: Get a podcast episode transcript
    question: Can I get a clean markdown transcript of a podcast episode with speaker names and timestamps?
  phrasing_ops: 1
  slug: spoken-md-transcripts-api
artifact_total: 23
common:
- group: other
  href: https://artifacts.apis.io/spoken-md/capabilities/spoken-md-capability-edges.yml
  title: spoken-md Business Capability Map
  type: CapabilityMap
  url: capabilities/spoken-md-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/spoken-md/plans/spoken-md-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/spoken-md-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/spoken-md/rules/spoken-md-rules.yml
  title: ''
  type: Spectral
  url: rules/spoken-md-rules.yml
- group: design
  href: https://artifacts.apis.io/spoken-md/json-ld/spoken-md-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/spoken-md-context.jsonld
- group: design
  href: https://artifacts.apis.io/spoken-md/vocabulary/spoken-md-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/spoken-md-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/spoken-md/data-model/spoken-md-data-model.yml
  title: ''
  type: DataModel
  url: data-model/spoken-md-data-model.yml
- group: auth
  href: https://artifacts.apis.io/spoken-md/authentication/spoken-md-authentication.yml
  title: ''
  type: Authentication
  url: authentication/spoken-md-authentication.yml
- group: design
  href: https://artifacts.apis.io/spoken-md/errors/spoken-md-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/spoken-md-problem-types.yml
- group: design
  href: https://artifacts.apis.io/spoken-md/conformance/spoken-md-conformance.yml
  title: ''
  type: Conformance
  url: conformance/spoken-md-conformance.yml
- group: agent
  href: https://artifacts.apis.io/spoken-md/llms/spoken-md-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/spoken-md-llms.txt
- group: agent
  href: https://artifacts.apis.io/spoken-md/well-known/spoken-md-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/spoken-md-well-known.yml
- group: other
  href: https://artifacts.apis.io/spoken-md/hosts/spoken-md-hosts.yml
  title: ''
  type: Hosts
  url: hosts/spoken-md-hosts.yml
- group: other
  href: https://artifacts.apis.io/spoken-md/vendors/spoken-md-vendors.yml
  title: ''
  type: Vendors
  url: vendors/spoken-md-vendors.yml
- group: build
  href: https://artifacts.apis.io/spoken-md/packages/spoken-md-packages.yml
  title: ''
  type: SDKs
  url: packages/spoken-md-packages.yml
- group: build
  href: https://artifacts.apis.io/spoken-md/packages/spoken-md-packages.yml
  title: ''
  type: Packages
  url: packages/spoken-md-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://spoken.md/terms.html
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://spoken.md/privacy.html
- group: docs
  title: ''
  type: APIReference
  url: https://spoken.md/podcast-transcript-api
- group: auth
  href: https://artifacts.apis.io/spoken-md/security/spoken-md-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/spoken-md-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://spoken.md/
- group: commercial
  title: ''
  type: Pricing
  url: https://spoken.md/#pricing
- group: start
  title: ''
  type: GettingStarted
  url: https://spoken.md/#how-it-works
- group: operate
  title: ''
  type: Support
  url: https://spoken.md/#contact
- group: commercial
  href: https://artifacts.apis.io/spoken-md/terms/spoken-md-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/spoken-md-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/spoken-md/privacy/spoken-md-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/spoken-md-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/spoken-md/eligibility/spoken-md-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/spoken-md-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/spoken-md/ai-preferences/spoken-md-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/spoken-md-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/spoken-md/data-license/spoken-md-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/spoken-md-data-license.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://spoken.md/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://spoken.md/.well-known/skills/index.json
created: '2026-10-31'
description: Spoken.md provides a Podcast Transcript API that returns clean Markdown with real speaker names. Users can fetch a single episode or an entire show’s back catalog without a subscription, enabling AI agents to process podcast content easily.
finops:
- has_sources: true
  method: derived
  name: spoken-md Finops
  primary_unit: ''
  service_category: ''
  slug: spoken-md-finops
  template: true
image: https://spoken.md/og-image.png
json_schemas:
- name: EpisodeRef
  property_count: 3
  slug: spoken-md-episode-ref
- name: Follow
  property_count: 6
  slug: spoken-md-follow
- name: NewEpisode
  property_count: 4
  slug: spoken-md-new-episode
- name: SearchResult
  property_count: 5
  slug: spoken-md-search-result
jsonld:
- class_count: 5
  name: Spoken Md Context
  property_count: 12
  slug: spoken-md-context
layout: provider
modified: '2026-10-31'
name: spoken-md
nav: Providers
network: true
overview: 'spoken-md publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Balance API, Buy API, Following API, and 6 more. Tagged areas include Podcasts, Transcripts, Markdown, and Artificial Intelligence.


  The spoken-md catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  spoken-md''s developer surface includes authentication, API reference, pricing, getting-started guide, support, and 25 more developer resources.'
plans:
- name: spoken-md Plans Pricing
  plan_count: 6
  slug: spoken-md-plans-pricing
random_paper: 30
rate_limits:
- limit_count: 0
  name: spoken-md Rate Limits
  slug: spoken-md-rate-limits
rules:
- authorship: generated
  effective_rule_count: 56
  extends:
  - spectral:oas
  name: spoken-md API Rules
  rule_count: 15
  severity_counts:
    error: 10
    hint: 0
    info: 4
    warn: 1
  slug: spoken-md-rules
scopes:
- name: spoken-md Scopes
  scope_count: 3
  slug: spoken-md-scopes
  summary_line: 3 scopes
score:
  band: developing
  composite: 49.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.1
      facet: regulatory
      mean: 15.1
      score: 29.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 47.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.16
  coverage:
    artifact_dirs: 42
    catalog_earned: 66.2
    catalog_earned_first_party: 12.0
    catalog_gap: 48.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -3.4
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 61.7
    developer_ergonomics: 49.3
    discoverability: 75.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 52.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 8
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/spoken-md/spoken-md-2026-11-03T143643.png
security:
- kind: authentication
  name: spoken-md Authentication
  slug: spoken-md-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: spoken-md Domain Security
  slug: spoken-md-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
skill_count: 1
skills:
- name: spoken-md
  slug: spoken-md-agents
  url: https://artifacts.apis.io/spoken-md/skills/spoken-md-agents.md
slug: spoken-md
tags:
- Podcasts
- Transcripts
- Markdown
- Artificial Intelligence
website: https://spoken.md/
---
