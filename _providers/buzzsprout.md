---
access_model:
  confidence: medium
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
  - security
  trial: false
  try_now: true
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
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 39.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Buzzsprout Agentic Access
  operation_count: 5
  slug: buzzsprout-agentic-access
  summary_line: 5 operations · 2 acting
api_count: 1
apis:
- baseURL: https://www.buzzsprout.com/api
  baseurl_source: declared
  description: The episodes belonging to a Buzzsprout podcast.
  name: Buzzsprout Episodes API
  phrasing_intents:
  - id: listEpisodes
    intent: List a podcast's episodes
    question: What episodes are on my podcast?
  - id: createEpisode
    intent: Add an episode to a podcast
    question: How do I upload a new episode to my podcast?
  - id: getEpisode
    intent: Get one podcast episode
    question: What are the details of a single episode?
  - id: updateEpisode
    intent: Update a podcast episode
    question: How do I change the title or tags of an existing episode?
  phrasing_ops: 4
  slug: buzzsprout-episodes-api
- baseURL: https://www.buzzsprout.com/api
  baseurl_source: declared
  description: The podcasts on a Buzzsprout account.
  name: Buzzsprout Podcasts API
  phrasing_intents:
  - id: listPodcasts
    intent: List my podcasts
    question: Which podcasts are on my Buzzsprout account?
  phrasing_ops: 1
  slug: buzzsprout-podcasts-api
artifact_total: 17
collections:
- collection_type: open
  name: Buzzsprout Episodes API
  slug: open-buzzsprout-episodes-api
- collection_type: open
  name: Buzzsprout Episodes Podcasts API
  slug: open-buzzsprout-podcasts-api
- collection_type: open
  name: Buzzsprout API
  slug: open-buzzsprout
common:
- group: design
  href: https://artifacts.apis.io/buzzsprout/rules/buzzsprout-rules.yml
  title: ''
  type: Spectral
  url: rules/buzzsprout-rules.yml
- group: design
  href: https://artifacts.apis.io/buzzsprout/json-ld/buzzsprout-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/buzzsprout-context.jsonld
- group: design
  href: https://artifacts.apis.io/buzzsprout/vocabulary/buzzsprout-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/buzzsprout-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/buzzsprout/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/buzzsprout/data-model/buzzsprout-data-model.yml
  title: ''
  type: DataModel
  url: data-model/buzzsprout-data-model.yml
- group: operate
  href: https://artifacts.apis.io/buzzsprout/changelog/buzzsprout-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/buzzsprout-changelog.yml
- group: design
  href: https://artifacts.apis.io/buzzsprout/errors/buzzsprout-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/buzzsprout-problem-types.yml
- group: design
  href: https://artifacts.apis.io/buzzsprout/conformance/buzzsprout-conformance.yml
  title: ''
  type: Conformance
  url: conformance/buzzsprout-conformance.yml
- group: other
  href: https://artifacts.apis.io/buzzsprout/overlays/buzzsprout-episodes-api-phrasing-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/buzzsprout-episodes-api-phrasing-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/buzzsprout/well-known/buzzsprout-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/buzzsprout-well-known.yml
- group: other
  href: https://artifacts.apis.io/buzzsprout/hosts/buzzsprout-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/buzzsprout-hosts.yml
- group: build
  href: https://artifacts.apis.io/buzzsprout/integrations/buzzsprout-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/buzzsprout-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/buzzsprout/vendors/buzzsprout-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/buzzsprout-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.buzzsprout.com/tos
- group: operate
  title: ''
  type: Support
  url: https://www.buzzsprout.com/help
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.buzzsprout.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.buzzsprout.com/pricing
- group: start
  title: ''
  type: Login
  url: https://www.buzzsprout.com/login
- group: agent
  href: https://artifacts.apis.io/buzzsprout/agentic-access/buzzsprout-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/buzzsprout-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/buzzsprout/security/buzzsprout-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/buzzsprout-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/buzzsprout/authentication/buzzsprout-authentication.yml
  title: ''
  type: Authentication
  url: authentication/buzzsprout-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/buzzsprout
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/buzzsprout
- group: company
  title: ''
  type: Website
  url: https://www.buzzsprout.com
- group: docs
  title: ''
  type: Documentation
  url: https://github.com/buzzsprout/buzzsprout-api
- group: commercial
  href: https://artifacts.apis.io/buzzsprout/plans/buzzsprout-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/buzzsprout-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/buzzsprout/rate-limits/buzzsprout-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/buzzsprout-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/buzzsprout/finops/buzzsprout-finops.yml
  title: ''
  type: FinOps
  url: finops/buzzsprout-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.buzzsprout.com/blog
coverage:
  checked: '2026-12-23'
  detail: API documentation pages return HTML UI with no OpenAPI or other machine-readable contract.
  evidence:
  - status: 200
    url: https://api.buzzsprout.com/api-docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-07-05'
description: Buzzsprout is a podcast hosting platform that handles hosting, distribution, promotion, and analytics for podcasters - uploading and optimizing audio, publishing an RSS feed, listing shows in directories like Apple Podcasts and Spotify, and reporting on plays. Buzzsprout also exposes a documented public REST API (base https://www.buzzsprout.com/api) so third parties can programmatically read and manage the podcasts and episodes on an account. The API is RESTful, JSON-serialized, SSL-only, and authenticated with a per-account token.
finops:
- has_sources: true
  method: generated
  name: Buzzsprout Finops
  primary_unit: ''
  service_category: Media and Podcast Hosting
  slug: buzzsprout-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/buzzsprout.png
json_schemas:
- name: EpisodeInput
  property_count: 20
  slug: buzzsprout-episode-input
- name: Episode
  property_count: 22
  slug: buzzsprout-episode
- name: Podcast
  property_count: 18
  slug: buzzsprout-podcast
jsonld:
- class_count: 2
  name: Buzzsprout Context
  property_count: 34
  slug: buzzsprout-context
layout: provider
modified: '2026-07-05'
name: Buzzsprout
nav: Providers
network: true
overview: 'Buzzsprout publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Episodes API and Podcasts API. Tagged areas include Podcasts, Podcast Hosting, Audio, Media, and Episodes.


  The Buzzsprout catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Buzzsprout''s developer surface includes changelog, support, pricing, authentication, documentation, engineering blog, and 23 more developer resources.'
plans:
- name: Buzzsprout Plans Pricing
  plan_count: 5
  slug: buzzsprout-plans-pricing
random_paper: 24
rate_limits:
- limit_count: 2
  name: Buzzsprout Rate Limits
  slug: buzzsprout-rate-limits
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: Buzzsprout API Rules
  rule_count: 53
  severity_counts:
    error: 51
    hint: 0
    info: 1
    warn: 1
  slug: buzzsprout-rules
score:
  band: developing
  composite: 47.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.87
      facet: regulatory
      mean: 15.1
      score: 20.9
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 46.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 47.05
  coverage:
    artifact_dirs: 30
    catalog_earned: 64.8
    catalog_earned_first_party: 0.0
    catalog_gap: 50.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 17.9
  facets:
    access_clarity: 42.6
    contract_governance: 35.6
    contract_quality: 67.3
    developer_ergonomics: 37.8
    discoverability: 66.1
    operational_transparency: 23.8
  previous_composite: 29.1
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/buzzsprout/buzzsprout-2026-07-25T204129.png
security:
- kind: authentication
  name: Buzzsprout Authentication
  slug: buzzsprout-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Buzzsprout Domain Security
  slug: buzzsprout-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: buzzsprout-episode-create-and-list
  slug: buzzsprout-episode-create-and-list
  url: https://artifacts.apis.io/buzzsprout/skills/buzzsprout-episode-create-and-list.md
slug: buzzsprout
tags:
- Podcasts
- Podcast Hosting
- Audio
- Media
- Episodes
- RSS
website: https://www.buzzsprout.com
---
