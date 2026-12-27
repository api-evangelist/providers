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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: verified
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
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: verified
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 51.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 35
  human_in_the_loop: 1
  name: MemeStack Agentic Access
  operation_count: 78
  slug: memestack-ai-agentic-access
  summary_line: 78 operations · 35 acting · 1 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.memestack.ai
  baseurl_source: declared
  description: The signed-in user's profile, upload quota and badges.
  name: MemeStack Account API
  slug: memestack-ai-account-api
- baseURL: https://api.memestack.ai
  baseurl_source: declared
  description: 'Pay-per-call routes for AI agents: x402 (USDC on Base) or L402 (Lightning). No account.'
  name: MemeStack Agent payments API
  slug: memestack-ai-agent-payments-api
- baseURL: https://api.memestack.ai
  baseurl_source: declared
  description: Public and private collections of images.
  name: MemeStack Collections API
  slug: memestack-ai-collections-api
- baseURL: https://api.memestack.ai
  baseurl_source: declared
  description: Developer API plans, the signed-in account and its API keys.
  name: MemeStack Developer account API
  slug: memestack-ai-developer-account-api
- baseURL: https://api.memestack.ai
  baseurl_source: declared
  description: Tenor v2-compatible search for still images. Every call needs a key (the key query parameter or an X-API-Key header).
  name: MemeStack Developer API
  slug: memestack-ai-developer-api-api
- baseURL: https://api.memestack.ai
  baseurl_source: declared
  description: Bug reports, feature requests, and requests for an image you could not find.
  name: MemeStack Feedback API
  slug: memestack-ai-feedback-api
- baseURL: https://api.memestack.ai
  baseurl_source: declared
  description: AI image generation for signed-in users, paid with a prepaid credit or a Lightning offer.
  name: MemeStack Generation API
  slug: memestack-ai-generation-api
- baseURL: https://api.memestack.ai
  baseurl_source: declared
  description: 'One image: its metadata, its bytes, visually similar and semantically related images, its chart editions, and whether MemeStack made it. Public, no key.'
  name: MemeStack Images API
  slug: memestack-ai-images-api
- baseURL: https://api.memestack.ai
  baseurl_source: declared
  description: Archive imports (a zip or a list of URLs) for signed-in users.
  name: MemeStack Imports API
  slug: memestack-ai-imports-api
- baseURL: https://api.memestack.ai
  baseurl_source: declared
  description: The most-zapped images and the top zappers, by period. Public, no key.
  name: MemeStack Leaderboard API
  slug: memestack-ai-leaderboard-api
- baseURL: https://api.memestack.ai
  baseurl_source: declared
  description: The points of the Memeverse map, every image placed by meaning.
  name: MemeStack Memeverse API
  slug: memestack-ai-memeverse-api
- baseURL: https://api.memestack.ai
  baseurl_source: declared
  description: Every price in USD and sats, the premium products, and their Lightning or card checkout.
  name: MemeStack Premium and prices API
  slug: memestack-ai-premium-and-prices-api
- baseURL: https://api.memestack.ai
  baseurl_source: declared
  description: Notices of illegal content (EU DSA) and TAKE IT DOWN Act takedown requests.
  name: MemeStack Reports and takedowns API
  slug: memestack-ai-reports-and-takedowns-api
- baseURL: https://api.memestack.ai
  baseurl_source: declared
  description: Find images by meaning, by the words printed inside them, or by another copy of the image. Public, no key.
  name: MemeStack Search API
  slug: memestack-ai-search-api
- baseURL: https://api.memestack.ai
  baseurl_source: declared
  description: Health check.
  name: MemeStack Service API
  slug: memestack-ai-service-api
- baseURL: https://api.memestack.ai
  baseurl_source: declared
  description: Tag autocomplete and the most-used tags. Public, no key.
  name: MemeStack Tags API
  slug: memestack-ai-tags-api
- baseURL: https://api.memestack.ai
  baseurl_source: declared
  description: Upload an image, mark your own upload controversial, or claim an image as your own work. Signed in.
  name: MemeStack Uploads API
  slug: memestack-ai-uploads-api
- baseURL: https://api.memestack.ai
  baseurl_source: declared
  description: Public profiles and a user's images and tags. Public, no key.
  name: MemeStack Users API
  slug: memestack-ai-users-api
- baseURL: https://api.memestack.ai
  baseurl_source: declared
  description: 'Lightning zaps: an invoice for an image''s creator, the payment proof, and your zap history.'
  name: MemeStack Zaps API
  slug: memestack-ai-zaps-api
artifact_total: 31
common:
- group: other
  href: https://artifacts.apis.io/memestack-ai/capabilities/memestack-ai-capability-edges.yml
  title: MemeStack Business Capability Map
  type: CapabilityMap
  url: capabilities/memestack-ai-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/memestack-ai/agentic-access/memestack-ai-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/memestack-ai-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/memestack-ai/rules/memestack-ai-rules.yml
  title: ''
  type: Spectral
  url: rules/memestack-ai-rules.yml
- group: design
  href: https://artifacts.apis.io/memestack-ai/json-ld/memestack-ai-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/memestack-ai-context.jsonld
- group: design
  href: https://artifacts.apis.io/memestack-ai/vocabulary/memestack-ai-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/memestack-ai-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/memestack-ai/data-model/memestack-ai-data-model.yml
  title: ''
  type: DataModel
  url: data-model/memestack-ai-data-model.yml
- group: design
  href: https://artifacts.apis.io/memestack-ai/conventions/memestack-ai-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/memestack-ai-conventions.yml
- group: design
  href: https://artifacts.apis.io/memestack-ai/conventions/memestack-ai-conventions.yml
  title: ''
  type: Conventions
  url: conventions/memestack-ai-conventions.yml
- group: auth
  href: https://artifacts.apis.io/memestack-ai/security/memestack-ai-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/memestack-ai-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/memestack-ai/errors/memestack-ai-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/memestack-ai-problem-types.yml
- group: design
  href: https://artifacts.apis.io/memestack-ai/conformance/memestack-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/memestack-ai-conformance.yml
- group: agent
  href: https://artifacts.apis.io/memestack-ai/llms/memestack-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/memestack-ai-llms.txt
- group: auth
  href: https://artifacts.apis.io/memestack-ai/well-known/memestack-ai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/memestack-ai-security.txt
- group: agent
  href: https://artifacts.apis.io/memestack-ai/well-known/memestack-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/memestack-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/memestack-ai/hosts/memestack-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/memestack-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/memestack-ai/vendors/memestack-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/memestack-ai-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://memestack.ai/login
- group: auth
  href: https://artifacts.apis.io/memestack-ai/authentication/memestack-ai-authentication.yml
  title: ''
  type: Authentication
  url: authentication/memestack-ai-authentication.yml
- group: auth
  href: https://artifacts.apis.io/memestack-ai/security/memestack-ai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/memestack-ai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/memestack-ai/security/memestack-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/memestack-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://memestack.ai/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://memestack.ai/developers
- group: docs
  title: ''
  type: Documentation
  url: https://memestack.ai/developers
- group: docs
  title: ''
  type: APIReference
  url: https://api.memestack.ai/openapi.json
- group: start
  title: ''
  type: GettingStarted
  url: https://memestack.ai/about
- group: operate
  title: ''
  type: Support
  url: https://memestack.ai/contact
- group: company
  title: ''
  type: Blog
  url: https://memestack.ai/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://memestack.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://memestack.ai/privacy
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://memestack.ai/.well-known/agent-skills/index.json
created: '2026-11-18'
description: MemeStack is a visual search engine that lets users find memes, infographics, charts, and screenshots by meaning, text, or image similarity. It offers both a free tier with limited calls and paid plans for higher usage, supports developers via a Search API (v2) and an Open API (v1), and integrates Lightning payments for creator tips. The platform emphasizes community‑driven content, creator ownership, and safe‑search filtering.
image: https://memestack.ai/og-banner.png
json_schemas:
- name: ArchiveImport
  property_count: 15
  slug: memestack-ai-archive-import
- name: ChartMeta
  property_count: 23
  slug: memestack-ai-chart-meta
- name: ImageRecord
  property_count: 46
  slug: memestack-ai-image-record
- name: ImageRights
  property_count: 9
  slug: memestack-ai-image-rights
- name: TenorResult
  property_count: 13
  slug: memestack-ai-tenor-result
- name: TransparencyCounts
  property_count: 3
  slug: memestack-ai-transparency-counts
jsonld:
- class_count: 15
  name: Memestack Ai Context
  property_count: 132
  slug: memestack-ai-context
layout: provider
modified: '2026-11-18'
name: MemeStack
nav: Providers
network: true
overview: 'MemeStack publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 19 APIs, including Account API, Agent payments API, Collections API, and 16 more. Tagged areas include Visual Search, Memes, Infographics, Charts, and Community.


  The MemeStack catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  MemeStack''s developer surface includes authentication, documentation, API reference, getting-started guide, support, engineering blog, and 24 more developer resources.'
random_paper: 1
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: MemeStack API Rules
  rule_count: 57
  severity_counts:
    error: 43
    hint: 0
    info: 4
    warn: 10
  slug: memestack-ai-rules
score:
  band: developing
  composite: 49.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.53
      facet: regulatory
      mean: 15.1
      score: 32.0
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 47.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 49.7
  coverage:
    artifact_dirs: 23
    catalog_earned: 62.8
    catalog_earned_first_party: 0.0
    catalog_gap: 52.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 22.0
    contract_quality: 70.6
    developer_ergonomics: 62.1
    discoverability: 83.9
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 49.7
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 19
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 32.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: authentication
  name: MemeStack Authentication
  slug: memestack-ai-authentication
  summary_line: apiKey/http · 3 schemes
- kind: domain-security
  name: MemeStack Domain Security
  slug: memestack-ai-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: MemeStack Vulnerability Disclosure
  slug: memestack-ai-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: memestack-ai
tags:
- Visual Search
- Memes
- Infographics
- Charts
- Community
website: https://memestack.ai/
---
