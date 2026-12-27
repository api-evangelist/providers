---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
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
    cli: quarter
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 15.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Read API for public social media data across major platforms. Provides endpoints for profiles, posts, comments, followers, search, transcripts, audience, contacts, and ads.
  name: SocialLens API
  slug: sociallens-api
- baseURL: https://api.sociallens.dev/v1
  baseurl_source: declared
  description: SocialLens (sociallens.dev) is a read API for public social media data from 17 networks (Instagram, TikTok, X, Reddit, YouTube, Facebook, LinkedIn, Threads, Pinterest). One Bearer key reads public pro
  name: SocialLens (sociallens.dev) Social Media Data API API
  slug: sociallens-sociallens-dev-social-media-data-api-api
artifact_total: 11
common:
- group: commercial
  href: https://artifacts.apis.io/sociallens-dev/plans/sociallens-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sociallens-dev-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/sociallens-dev/rules/sociallens-dev-rules.yml
  title: ''
  type: Spectral
  url: rules/sociallens-dev-rules.yml
- group: design
  href: https://artifacts.apis.io/sociallens-dev/json-ld/sociallens-dev-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/sociallens-dev-context.jsonld
- group: design
  href: https://artifacts.apis.io/sociallens-dev/vocabulary/sociallens-dev-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/sociallens-dev-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/sociallens-dev/data-model/sociallens-dev-data-model.yml
  title: ''
  type: DataModel
  url: data-model/sociallens-dev-data-model.yml
- group: build
  href: https://artifacts.apis.io/sociallens-dev/cli/sociallens-dev-cli.yml
  title: ''
  type: CLI
  url: cli/sociallens-dev-cli.yml
- group: design
  href: https://artifacts.apis.io/sociallens-dev/errors/sociallens-dev-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/sociallens-dev-problem-types.yml
- group: design
  href: https://artifacts.apis.io/sociallens-dev/conformance/sociallens-dev-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sociallens-dev-conformance.yml
- group: agent
  href: https://artifacts.apis.io/sociallens-dev/llms/sociallens-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sociallens-dev-llms.txt
- group: other
  href: https://artifacts.apis.io/sociallens-dev/hosts/sociallens-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sociallens-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/sociallens-dev/vendors/sociallens-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sociallens-dev-vendors.yml
- group: build
  href: https://artifacts.apis.io/sociallens-dev/packages/sociallens-dev-packages.yml
  title: ''
  type: SDKs
  url: packages/sociallens-dev-packages.yml
- group: build
  href: https://artifacts.apis.io/sociallens-dev/packages/sociallens-dev-packages.yml
  title: ''
  type: Packages
  url: packages/sociallens-dev-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://api.sociallens.dev/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://api.sociallens.dev/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://api.sociallens.dev/pricing
- group: start
  title: ''
  type: Login
  url: https://api.sociallens.dev/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/sociallensapi
- group: company
  title: ''
  type: Blog
  url: https://api.sociallens.dev/blog
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.sociallens.dev</code
- group: auth
  href: https://artifacts.apis.io/sociallens-dev/security/sociallens-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sociallens-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sociallens.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://sociallens.dev/docs
- group: docs
  title: ''
  type: APIReference
  url: https://sociallens.dev/api
created: '2026-12-16'
description: SocialLens provides a developer API that aggregates public social media data across major platforms such as TikTok, Instagram, YouTube, X (Twitter), Reddit, Facebook, LinkedIn, Threads, and Pinterest. It offers unified endpoints to retrieve profile metrics, post details, follower counts, and audience demographics, delivering consistent JSON responses. The service emphasizes simplicity, no-card-required free tier, and transparent pricing, enabling developers to integrate social insights without handling individual platform APIs.
json_schemas:
- name: AccountList
  property_count: 12
  slug: sociallens-dev-account-list
- name: CommentList
  property_count: 12
  slug: sociallens-dev-comment-list
- name: PostList
  property_count: 13
  slug: sociallens-dev-post-list
- name: Post
  property_count: 19
  slug: sociallens-dev-post
- name: Profile
  property_count: 43
  slug: sociallens-dev-profile
jsonld:
- class_count: 11
  name: Sociallens Dev Context
  property_count: 75
  slug: sociallens-dev-context
layout: provider
modified: '2026-12-16'
name: SocialLens
nav: Providers
network: true
overview: 'SocialLens publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including (sociallens.dev) Social Media Data API API, and 1 more. Tagged areas include Social Media, Data Aggregation, Developer Tools, and Free Tier.


  The SocialLens catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  SocialLens'' developer surface includes CLI, pricing, engineering blog, documentation, API reference, and 19 more developer resources.'
plans:
- name: SocialLens Plans Pricing
  plan_count: 3
  slug: sociallens-dev-plans-pricing
random_paper: 33
rules:
- authorship: generated
  effective_rule_count: 110
  extends:
  - spectral:oas
  name: SocialLens API Rules
  rule_count: 69
  severity_counts:
    error: 65
    hint: 0
    info: 1
    warn: 3
  slug: sociallens-dev-rules
score:
  band: developing
  composite: 45.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.25
      facet: regulatory
      mean: 15.1
      score: 13.4
      weight: 0.15
    base: 45.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.33
  coverage:
    artifact_dirs: 20
    catalog_earned: 67.8
    catalog_earned_first_party: 12.0
    catalog_gap: 47.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 60.3
    developer_ergonomics: 44.2
    discoverability: 60.7
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 45.3
  provenance:
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: domain-security
  name: SocialLens Domain Security
  slug: sociallens-dev-domain-security
  summary_line: TLSv1.3 · DMARC
slug: sociallens-dev
tags:
- Social Media
- Data Aggregation
- Developer Tools
- Free Tier
website: https://sociallens.dev/
---
