---
access_model:
  confidence: high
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
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: full
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 57.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 11
  human_in_the_loop: 0
  name: Podcast to Text Agentic Access
  operation_count: 21
  slug: podcaststotext-com-agentic-access
  summary_line: 21 operations · 11 acting
api_count: 1
apis:
- baseURL: https://podcaststotext.com
  baseurl_source: declared
  description: The Episodes API from Podcast to Text — 1 operation(s) for episodes.
  name: Podcast to Text Episodes API
  slug: podcaststotext-com-episodes-api
- baseURL: https://podcaststotext.com
  baseurl_source: declared
  description: The Podcasts API from Podcast to Text — 2 operation(s) for podcasts.
  name: Podcast to Text Podcasts API
  slug: podcaststotext-com-podcasts-api
- baseURL: https://podcaststotext.com
  baseurl_source: declared
  description: The Shows API from Podcast to Text — 1 operation(s) for shows.
  name: Podcast to Text Shows API
  slug: podcaststotext-com-shows-api
- baseURL: https://podcaststotext.com
  baseurl_source: declared
  description: The Transcriptions API from Podcast to Text — 5 operation(s) for transcriptions.
  name: Podcast to Text Transcriptions API
  slug: podcaststotext-com-transcriptions-api
- baseURL: https://podcaststotext.com
  baseurl_source: declared
  description: The Uploads API from Podcast to Text — 1 operation(s) for uploads.
  name: Podcast to Text Uploads API
  slug: podcaststotext-com-uploads-api
- baseURL: https://podcaststotext.com
  baseurl_source: declared
  description: The Usage API from Podcast to Text — 1 operation(s) for usage.
  name: Podcast to Text Usage API
  slug: podcaststotext-com-usage-api
- baseURL: https://podcaststotext.com
  baseurl_source: declared
  description: The Webhooks API from Podcast to Text — 5 operation(s) for webhooks.
  name: Podcast to Text Webhooks API
  slug: podcaststotext-com-webhooks-api
artifact_total: 15
asyncapis:
- description: ''
  name: Podcaststotext Com Webhooks
  slug: podcaststotext-com-webhooks
common:
- group: other
  href: https://artifacts.apis.io/podcaststotext-com/capabilities/podcaststotext-com-capability-edges.yml
  title: Podcast to Text Business Capability Map
  type: CapabilityMap
  url: capabilities/podcaststotext-com-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/podcaststotext-com/agentic-access/podcaststotext-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/podcaststotext-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/podcaststotext-com/rate-limits/podcaststotext-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/podcaststotext-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/podcaststotext-com/plans/podcaststotext-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/podcaststotext-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/podcaststotext-com/rules/podcaststotext-com-rules.yml
  title: ''
  type: Spectral
  url: rules/podcaststotext-com-rules.yml
- group: design
  href: https://artifacts.apis.io/podcaststotext-com/json-ld/podcaststotext-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/podcaststotext-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/podcaststotext-com/vocabulary/podcaststotext-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/podcaststotext-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/podcaststotext-com/asyncapi/podcaststotext-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/podcaststotext-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/podcaststotext-com/data-model/podcaststotext-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/podcaststotext-com-data-model.yml
- group: auth
  href: https://artifacts.apis.io/podcaststotext-com/authentication/podcaststotext-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/podcaststotext-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/podcaststotext-com/errors/podcaststotext-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/podcaststotext-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/podcaststotext-com/conformance/podcaststotext-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/podcaststotext-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/podcaststotext-com/llms/podcaststotext-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/podcaststotext-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/podcaststotext-com/well-known/podcaststotext-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/podcaststotext-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/podcaststotext-com/hosts/podcaststotext-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/podcaststotext-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/podcaststotext-com/vendors/podcaststotext-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/podcaststotext-com-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://podcaststotext.com/news
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/marstyl99
- group: start
  title: ''
  type: GettingStarted
  url: https://podcaststotext.com/docs/quickstart
- group: auth
  href: https://artifacts.apis.io/podcaststotext-com/security/podcaststotext-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/podcaststotext-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://podcaststotext.com/
- group: docs
  title: ''
  type: Documentation
  url: https://podcaststotext.com/docs
- group: start
  title: ''
  type: DeveloperPortal
  url: https://podcaststotext.com/developers
- group: commercial
  title: ''
  type: Pricing
  url: https://podcaststotext.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://podcaststotext.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://podcaststotext.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://podcaststotext.com/privacy
- group: operate
  title: ''
  type: Contact
  url: https://podcaststotext.com/contact
created: '2026-11-21'
description: Podcast to Text provides free, AI‑powered transcriptions of any podcast episode. Users can input links from Spotify, Apple Podcasts, YouTube or TikTok and receive full transcripts, show notes, chapters, translations, and social‑media ready posts. The service offers a live demo, easy sign‑up, and a pricing tier for higher‑volume needs, aiming to make podcast content searchable and repurposable.
image: https://podcaststotext.com/icons/og-image.jpg
jsonld:
- class_count: 2
  name: Podcaststotext Com Context
  property_count: 14
  slug: podcaststotext-com-context
layout: provider
modified: '2026-11-21'
name: Podcast to Text
nav: Providers
network: true
overview: 'Podcast to Text publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Episodes API, Podcasts API, Shows API, and 4 more. Tagged areas include Company, Podcasts, Transcription, Artificial Intelligence, and Audio.


  The Podcast to Text catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Podcast to Text''s developer surface includes authentication, getting-started guide, documentation, pricing, engineering blog, and 23 more developer resources.'
plans:
- name: Podcast to Text Plans Pricing
  plan_count: 5
  slug: podcaststotext-com-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 3
  name: Podcast to Text Rate Limits
  slug: podcaststotext-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 94
  extends:
  - spectral:oas
  name: Podcast to Text API Rules
  rule_count: 53
  severity_counts:
    error: 47
    hint: 0
    info: 1
    warn: 5
  slug: podcaststotext-com-rules
score:
  band: developing
  composite: 52.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 52.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 52.47
  coverage:
    artifact_dirs: 24
    catalog_earned: 74.8
    catalog_earned_first_party: 24.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 69.2
    developer_ergonomics: 44.2
    discoverability: 85.7
    operational_transparency: 40.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 52.5
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: Podcast to Text Authentication
  slug: podcaststotext-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: Podcast to Text Domain Security
  slug: podcaststotext-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: podcaststotext-com
tags:
- Company
- Podcasts
- Transcription
- Artificial Intelligence
- Audio
website: https://podcaststotext.com/
---
