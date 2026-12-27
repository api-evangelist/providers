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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://api.postdaily.app/v1
  baseurl_source: declared
  description: 'PostDaily API as documented publicly: 14 operations. Contract generated from the documentation by API Evangelist (2026-11-21); not the provider''s own document.'
  name: PostDaily API
  slug: postdaily-app-api
artifact_total: 12
common:
- group: other
  href: https://artifacts.apis.io/postdaily-app/capabilities/postdaily-app-capability-edges.yml
  title: PostDaily Business Capability Map
  type: CapabilityMap
  url: capabilities/postdaily-app-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/postdaily-app/plans/postdaily-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/postdaily-app-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/postdaily-app/rules/postdaily-app-rules.yml
  title: ''
  type: Spectral
  url: rules/postdaily-app-rules.yml
- group: design
  href: https://artifacts.apis.io/postdaily-app/json-ld/postdaily-app-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/postdaily-app-context.jsonld
- group: design
  href: https://artifacts.apis.io/postdaily-app/vocabulary/postdaily-app-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/postdaily-app-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/postdaily-app/data-model/postdaily-app-data-model.yml
  title: ''
  type: DataModel
  url: data-model/postdaily-app-data-model.yml
- group: operate
  href: https://artifacts.apis.io/postdaily-app/changelog/postdaily-app-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/postdaily-app-changelog.yml
- group: auth
  href: https://artifacts.apis.io/postdaily-app/security/postdaily-app-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/postdaily-app-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/postdaily-app/conformance/postdaily-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/postdaily-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/postdaily-app/llms/postdaily-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/postdaily-app-llms.txt
- group: auth
  href: https://artifacts.apis.io/postdaily-app/well-known/postdaily-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/postdaily-app-security.txt
- group: auth
  href: https://artifacts.apis.io/postdaily-app/well-known/postdaily-app-postdaily-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/postdaily-app-postdaily-security.txt
- group: agent
  href: https://artifacts.apis.io/postdaily-app/well-known/postdaily-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/postdaily-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/postdaily-app/hosts/postdaily-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/postdaily-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/postdaily-app/vendors/postdaily-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/postdaily-app-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://www.postdaily.app/login
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.postdaily.app/changelog
- group: auth
  href: https://artifacts.apis.io/postdaily-app/security/postdaily-app-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/postdaily-app-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/postdaily-app/security/postdaily-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/postdaily-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://postdaily.app/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.postdaily.app/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.postdaily.app/privacy
- group: operate
  title: ''
  type: Support
  url: https://www.postdaily.app/help
- group: company
  title: ''
  type: Blog
  url: https://www.postdaily.app/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.postdaily.app/pricing
coverage:
  checked: '2026-11-21'
  detail: No OpenAPI, AsyncAPI, GraphQL, or gRPC contract was found after probing known hosts; only 404 responses were returned.
  evidence:
  - status: 404
    url: https://api.postdaily.app/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-21'
description: PostDaily is a social media scheduler operating in the United Kingdom, enabling users to plan and publish posts across ten networks including Instagram, TikTok, YouTube, Facebook, Threads, Pinterest, X, LinkedIn, Bluesky, and Mastodon. It offers features like AI agents, content calendars, and tools for character counting and video checking, targeting creators and businesses seeking streamlined multi‑platform posting.
image: https://www.postdaily.app/og.jpg
json_schemas:
- name: PatchPostsPostidRequest
  property_count: 5
  slug: postdaily-app-patch-posts-postid-request
- name: PostMediaImportsRequest
  property_count: 1
  slug: postdaily-app-post-media-imports-request
- name: PostMediaUploadsRequest
  property_count: 2
  slug: postdaily-app-post-media-uploads-request
- name: PostPostsPostidRetryRequest
  property_count: 1
  slug: postdaily-app-post-posts-postid-retry-request
- name: PostPostsPostidScheduleRequest
  property_count: 4
  slug: postdaily-app-post-posts-postid-schedule-request
- name: PostPostsRequest
  property_count: 5
  slug: postdaily-app-post-posts-request
jsonld:
- class_count: 6
  name: Postdaily App Context
  property_count: 12
  slug: postdaily-app-context
layout: provider
modified: '2026-11-21'
name: PostDaily
nav: Providers
network: true
overview: 'PostDaily is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Social Media, Scheduler, Marketing, and Artificial Intelligence.


  The PostDaily catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  PostDaily''s developer surface includes changelog, support, engineering blog, pricing, and 21 more developer resources.'
plans:
- name: PostDaily Plans Pricing
  plan_count: 4
  slug: postdaily-app-plans-pricing
random_paper: 31
rules:
- authorship: generated
  effective_rule_count: 78
  extends:
  - spectral:oas
  name: PostDaily API Rules
  rule_count: 37
  severity_counts:
    error: 35
    hint: 0
    info: 1
    warn: 1
  slug: postdaily-app-rules
score:
  band: thin
  composite: 36.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.44
      facet: regulatory
      mean: 15.1
      score: 24.7
      weight: 0.15
    base: 34.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.2
  coverage:
    artifact_dirs: 22
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 27.6
    developer_ergonomics: 7.0
    discoverability: 83.9
    operational_transparency: 23.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 36.2
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: PostDaily Domain Security
  slug: postdaily-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: PostDaily Vulnerability Disclosure
  slug: postdaily-app-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: postdaily-app
tags:
- Company
- Social Media
- Scheduler
- Marketing
- Artificial Intelligence
- United Kingdom
website: https://postdaily.app/
---
