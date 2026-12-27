---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid · Open access
  onboarding: open
  pricing: paid
  public: true
  source:
  - plans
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
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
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
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 35.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Podcast.co Agentic Access
  operation_count: 11
  slug: podcast-co-agentic-access
  summary_line: 11 operations
api_count: 1
apis:
- baseURL: https://public-api.pod.co
  baseurl_source: declared
  description: The episodes API from Podcast.co — 3 operation(s) for episodes.
  name: Podcast.co Episodes API
  phrasing_intents:
  - id: listPodcastsEpisodes
    intent: List a podcast's episodes
    question: What episodes are published on a podcast?
  - id: getEpisode
    intent: Get a podcast episode
    question: How do I look up one episode by slug?
  - id: getEpisodePlayer
    intent: Get a podcast episode's player settings
    question: What player settings does a single episode have?
  phrasing_ops: 3
  slug: podcast-co-episodes-api
- baseURL: https://public-api.pod.co
  baseurl_source: declared
  description: The podcast page API from Podcast.co — 1 operation(s) for podcast page.
  name: Podcast.co podcast page API
  phrasing_intents:
  - id: getPodcastPageSettings
    intent: Get a podcast's page settings
    question: How do I get the settings for a podcast's page?
  phrasing_ops: 1
  slug: podcast-co-podcast-page-api
- baseURL: https://public-api.pod.co
  baseurl_source: declared
  description: The podcasts API from Podcast.co — 7 operation(s) for podcasts.
  name: Podcast.co Podcasts API
  phrasing_intents:
  - id: getPodcast
    intent: Get a podcast's details
    question: What are the details of a podcast?
  - id: getPodcastPlayer
    intent: Get a podcast's player settings
    question: How do I get the player settings for a podcast?
  - id: getPodcastSocials
    intent: Get a podcast's social links
    question: Where are a podcast's social media links?
  - id: getPodcastDirectories
    intent: Get a podcast's directories
    question: Which directories is a podcast listed in?
  - id: getPodcastDonations
    intent: Get a podcast's donations
    question: How much has a podcast been donated?
  - id: listPodcastHosts
    intent: List a podcast's hosts
    question: Who hosts a podcast?
  - id: listPodcastsEpisodes
    intent: List a podcast's episodes
    question: What episodes are in a podcast?
  phrasing_ops: 7
  slug: podcast-co-podcasts-api
- baseURL: https://public-api.pod.co
  baseurl_source: declared
  description: The subscribe button API from Podcast.co — 1 operation(s) for subscribe button.
  name: Podcast.co subscribe button API
  phrasing_intents:
  - id: getPodcastSubscribeButton
    intent: Get a subscribe button for a podcast
    question: How do I get the subscribe button code for a podcast?
  phrasing_ops: 1
  slug: podcast-co-subscribe-button-api
artifact_total: 11
common:
- group: other
  href: https://artifacts.apis.io/podcast-co/capabilities/podcast-co-capability-edges.yml
  title: Podcast.co Business Capability Map
  type: CapabilityMap
  url: capabilities/podcast-co-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/podcast-co/agentic-access/podcast-co-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/podcast-co-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/podcast-co/plans/podcast-co-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/podcast-co-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/podcast-co/rules/podcast-co-rules.yml
  title: ''
  type: Spectral
  url: rules/podcast-co-rules.yml
- group: design
  href: https://artifacts.apis.io/podcast-co/vocabulary/podcast-co-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/podcast-co-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/podcast-co/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/podcast-co/components/podcast-co-components.yml
  title: ''
  type: Components
  url: components/podcast-co-components.yml
- group: design
  href: https://artifacts.apis.io/podcast-co/lifecycle/podcast-co-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/podcast-co-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/podcast-co/errors/podcast-co-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/podcast-co-problem-types.yml
- group: design
  href: https://artifacts.apis.io/podcast-co/conformance/podcast-co-conformance.yml
  title: ''
  type: Conformance
  url: conformance/podcast-co-conformance.yml
- group: agent
  href: https://artifacts.apis.io/podcast-co/llms/podcast-co-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/podcast-co-llms.txt
- group: auth
  href: https://artifacts.apis.io/podcast-co/well-known/podcast-co-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/podcast-co-help-security.txt
- group: agent
  href: https://artifacts.apis.io/podcast-co/well-known/podcast-co-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/podcast-co-well-known.yml
- group: other
  href: https://artifacts.apis.io/podcast-co/hosts/podcast-co-hosts.yml
  title: ''
  type: Hosts
  url: hosts/podcast-co-hosts.yml
- group: other
  href: https://artifacts.apis.io/podcast-co/vendors/podcast-co-vendors.yml
  title: ''
  type: Vendors
  url: vendors/podcast-co-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.podcast.co/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.podcast.co/privacy
- group: start
  title: ''
  type: GettingStarted
  url: https://help.podcast.co/en/articles/2707433-create-setup-a-podcast-network
- group: docs
  title: ''
  type: Documentation
  url: https://help.podcast.co/
- group: docs
  title: ''
  type: APIReference
  url: https://developers-36dc921ce4.podcast.co/openapi_specs/public
- group: auth
  href: https://artifacts.apis.io/podcast-co/security/podcast-co-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/podcast-co-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://podcast.co/
- group: company
  title: ''
  type: Blog
  url: https://blog.podcast.co/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.podcast.co/pricing
- group: operate
  title: ''
  type: StatusPage
  url: https://status.podcast.co/
- group: operate
  title: ''
  type: Support
  url: https://help.podcast.co/en/
- group: start
  title: ''
  type: SignUp
  url: https://studio.podcast.co/login
- group: commercial
  href: https://artifacts.apis.io/podcast-co/terms/podcast-co-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/podcast-co-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/podcast-co/privacy/podcast-co-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/podcast-co-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/podcast-co/eligibility/podcast-co-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/podcast-co-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/podcast-co/ai-preferences/podcast-co-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/podcast-co-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/podcast-co/data-license/podcast-co-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/podcast-co-data-license.yml
created: '2026-10-28'
description: Podcast.co provides a SaaS platform that enables individuals and businesses to create, host, distribute, and monetize podcasts. Users can record, edit, and publish audio episodes, manage private podcast networks, and integrate with major podcast directories. The service offers analytics, customizable players, and tools for audience growth, making it a comprehensive solution for podcast production and distribution.
image: https://cdn.prod.website-files.com/625431f4d13ef362a77a5ed9/62667e4a28cb826f878ae102_Logo_Full.svg
layout: provider
modified: '2026-10-28'
name: Podcast.co
nav: Providers
network: true
overview: 'Podcast.co publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Episodes API, podcast page API, Podcasts API, and 1 more. Tagged areas include Podcasts, Hosting, Audio, Software-as-a-Service, and Media.


  The Podcast.co catalog on APIs.io includes 1 Spectral governance ruleset.


  Podcast.co''s developer surface includes getting-started guide, documentation, API reference, engineering blog, pricing, support, signup flow, and 25 more developer resources.'
plans:
- name: Podcast.co Plans Pricing
  plan_count: 1
  slug: podcast-co-plans-pricing
random_paper: 5
rate_limits:
- limit_count: 0
  name: Podcast.co Rate Limits
  slug: podcast-co-rate-limits
rules:
- authorship: generated
  effective_rule_count: 54
  extends:
  - spectral:oas
  name: Podcast.co API Rules
  rule_count: 13
  severity_counts:
    error: 10
    hint: 0
    info: 2
    warn: 1
  slug: podcast-co-rules
score:
  band: developing
  composite: 46.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 45.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.0
  coverage:
    artifact_dirs: 34
    catalog_earned: 50.8
    catalog_earned_first_party: 8.0
    catalog_gap: 64.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 22.0
    contract_quality: 45.8
    developer_ergonomics: 41.2
    discoverability: 83.9
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 46.0
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
    mcp: derived
    skills: unknown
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
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/podcast-co/podcast-co-2026-11-03T141332.png
security:
- kind: authentication
  name: Podcast.co Authentication
  slug: podcast-co-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Podcast.co Domain Security
  slug: podcast-co-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: get-podcast
  slug: podcast-co-get-podcast
  url: https://artifacts.apis.io/podcast-co/skills/podcast-co-get-podcast.md
slug: podcast-co
tags:
- Podcasts
- Hosting
- Audio
- Software-as-a-Service
- Media
website: https://podcast.co/
---
