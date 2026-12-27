---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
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
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 2
  human_in_the_loop: 0
  name: Rowix Agentic Access
  operation_count: 8
  slug: gifsnap-com-agentic-access
  summary_line: 8 operations · 2 acting
api_count: 1
apis:
- baseURL: https://gifsnap.com/api/v1
  baseurl_source: declared
  description: The Gifs API from Rowix — 4 operation(s) for gifs.
  name: Rowix Gifs API
  slug: gifsnap-com-gifs-api
- baseURL: https://gifsnap.com/api/v1
  baseurl_source: declared
  description: The Recommendations API from Rowix — 2 operation(s) for recommendations.
  name: Rowix Recommendations API
  slug: gifsnap-com-recommendations-api
- baseURL: https://gifsnap.com/api/v1
  baseurl_source: declared
  description: The Stickers API from Rowix — 2 operation(s) for stickers.
  name: Rowix Stickers API
  slug: gifsnap-com-stickers-api
artifact_total: 14
common:
- group: agent
  href: https://artifacts.apis.io/gifsnap-com/agentic-access/gifsnap-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/gifsnap-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/gifsnap-com/plans/gifsnap-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/gifsnap-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/gifsnap-com/rules/gifsnap-com-rules.yml
  title: ''
  type: Spectral
  url: rules/gifsnap-com-rules.yml
- group: design
  href: https://artifacts.apis.io/gifsnap-com/json-ld/gifsnap-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/gifsnap-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/gifsnap-com/vocabulary/gifsnap-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/gifsnap-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/gifsnap-com/data-model/gifsnap-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/gifsnap-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/gifsnap-com/errors/gifsnap-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/gifsnap-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/gifsnap-com/conformance/gifsnap-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/gifsnap-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/gifsnap-com/llms/gifsnap-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gifsnap-com-llms.txt
- group: other
  href: https://artifacts.apis.io/gifsnap-com/hosts/gifsnap-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gifsnap-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/gifsnap-com/packages/gifsnap-com-packages.yml
  title: ''
  type: SDKs
  url: packages/gifsnap-com-packages.yml
- group: build
  href: https://artifacts.apis.io/gifsnap-com/packages/gifsnap-com-packages.yml
  title: ''
  type: Packages
  url: packages/gifsnap-com-packages.yml
- group: operate
  title: ''
  type: Support
  url: https://gifsnap.com/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://gifsnap.com/privacy
- group: docs
  title: ''
  type: Documentation
  url: https://gifsnap.com/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://gifsnap.com/docs/nextjs
- group: docs
  title: ''
  type: APIReference
  url: https://gifsnap.com/developers
- group: auth
  href: https://artifacts.apis.io/gifsnap-com/security/gifsnap-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gifsnap-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gifsnap.com/
created: '2026-11-10'
description: GifSnap, powered by Rowix, offers a searchable library of GIFs and stickers, a GIF maker, and mobile apps for iOS and Android. Developers can integrate the GifSnap API and SDKs to add GIF search and creation capabilities to their applications, with extensive documentation and example code.
image: https://gifsnap.com/og-gifsnap-20261101.png
json_schemas:
- name: ForYouBatch
  property_count: 2
  slug: gifsnap-com-for-you-batch
- name: ForYouPage
  property_count: 6
  slug: gifsnap-com-for-you-page
- name: ForYouReceipt
  property_count: 2
  slug: gifsnap-com-for-you-receipt
- name: ForYouRequest
  property_count: 8
  slug: gifsnap-com-for-you-request
- name: Gif
  property_count: 11
  slug: gifsnap-com-gif
- name: MediaPage
  property_count: 3
  slug: gifsnap-com-media-page
jsonld:
- class_count: 19
  name: Gifsnap Com Context
  property_count: 57
  slug: gifsnap-com-context
layout: provider
modified: '2026-11-10'
name: Rowix
nav: Providers
network: true
overview: 'Rowix publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Gifs API, Recommendations API, and Stickers API. Tagged areas include GIF Search, GIF Maker, Mobile App, and Keyboard.


  The Rowix catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Rowix''s developer surface includes support, documentation, getting-started guide, API reference, and 15 more developer resources.'
plans:
- name: Rowix Plans Pricing
  plan_count: 3
  slug: gifsnap-com-plans-pricing
random_paper: 28
rules:
- authorship: generated
  effective_rule_count: 80
  extends:
  - spectral:oas
  name: Rowix API Rules
  rule_count: 39
  severity_counts:
    error: 35
    hint: 0
    info: 1
    warn: 3
  slug: gifsnap-com-rules
score:
  band: developing
  composite: 40.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.85
      facet: regulatory
      mean: 15.1
      score: 9.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 41.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 40.04
  coverage:
    artifact_dirs: 20
    catalog_earned: 69.8
    catalog_earned_first_party: 12.0
    catalog_gap: 45.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 35.6
    contract_quality: 64.8
    developer_ergonomics: 39.5
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 40.0
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/gifsnap-com/gifsnap-com-2026-12-08T212319.png
security:
- kind: domain-security
  name: Rowix Domain Security
  slug: gifsnap-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: gifsnap-com
tags:
- GIF Search
- GIF Maker
- Mobile App
- Keyboard
website: https://gifsnap.com/
---
