---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Free · Open access
  onboarding: open
  pricing: free
  public: true
  source:
  - plans
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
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
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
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
  score: 27.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Lobsters Agentic Access
  operation_count: 8
  slug: lobsters-agentic-access
  summary_line: 8 operations
api_count: 1
apis:
- baseURL: https://lobste.rs
  baseurl_source: spec
  description: Community discussion comments on stories
  name: Lobsters Comments API
  phrasing_intents:
  - id: getComment
    intent: Get a comment by short ID
    question: How do I fetch a single comment when I only have its short ID?
  phrasing_ops: 1
  slug: lobsters-comments-api
- baseURL: https://lobste.rs
  baseurl_source: spec
  conformant_ops: 4
  description: Technology link aggregation stories submitted by the community
  name: Lobsters Stories API
  phrasing_intents:
  - id: getHottestStories
    intent: List hottest stories
    question: What's trending on Lobsters right now?
  - id: getNewestStories
    intent: List newest stories
    question: What's the newest story on Lobsters?
  - id: getActiveStories
    intent: List stories with recent discussion
    question: Which stories are getting the most discussion?
  - id: getStoriesByTag
    intent: List stories tagged with a keyword
    question: What stories are tagged with a particular keyword?
  - id: getStory
    intent: Get a story and its comments
    question: How do I read a story and its comment thread?
  phrasing_ops: 5
  slug: lobsters-stories-api
- baseURL: https://lobste.rs
  baseurl_source: spec
  conformant_ops: 0
  description: Community-maintained taxonomy tags for categorizing stories
  name: Lobsters Tags API
  phrasing_intents:
  - id: getTags
    intent: List all tags
    question: What tags are used on Lobsters?
  phrasing_ops: 1
  slug: lobsters-tags-api
- baseURL: https://lobste.rs
  baseurl_source: spec
  description: Lobsters user profiles
  name: Lobsters Users API
  phrasing_intents:
  - id: getUser
    intent: Get a user's profile
    question: What karma and avatar does a user have?
  phrasing_ops: 1
  slug: lobsters-users-api
artifact_total: 24
collections:
- collection_type: open
  name: Lobsters Comments API
  slug: open-lobsters-comments-api
- collection_type: open
  name: Lobsters Comments Stories API
  slug: open-lobsters-stories-api
- collection_type: open
  name: Lobsters Comments Tags API
  slug: open-lobsters-tags-api
- collection_type: open
  name: Lobsters Comments Users API
  slug: open-lobsters-users-api
common:
- group: other
  href: https://artifacts.apis.io/lobsters/capabilities/lobsters-capability-edges.yml
  title: Lobsters Business Capability Map
  type: CapabilityMap
  url: capabilities/lobsters-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/lobsters/plans/plans.yml
  title: ''
  type: Plans
  url: plans/plans.yml
- group: operate
  href: https://artifacts.apis.io/lobsters/rate-limits/rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/lobsters/finops/finops.yml
  title: ''
  type: FinOps
  url: finops/finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.lobste.rs/
- group: operate
  title: ''
  type: IssueTracker
  url: https://github.com/lobsters/lobsters/issues
- group: auth
  title: ''
  type: SecurityPolicy
  url: https://github.com/lobsters/lobsters/blob/main/SECURITY.md
- group: docs
  title: ''
  type: ContributionGuide
  url: https://github.com/lobsters/lobsters/blob/main/CONTRIBUTING.md
- group: agent
  href: https://artifacts.apis.io/lobsters/agentic-access/lobsters-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/lobsters-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/lobsters/security/lobsters-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/lobsters-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/lobsters/security/lobsters-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lobsters-domain-security.yml
- group: build
  title: ''
  type: GitHub
  url: https://github.com/lobsters/lobsters
- group: company
  title: ''
  type: About
  url: https://lobste.rs/about
- group: other
  title: ''
  type: Tags
  url: https://lobste.rs/tags
- group: other
  title: ''
  type: RSS
  url: https://lobste.rs/rss
created: '2026-06-13'
description: Lobsters is a technology-focused link aggregation and community discussion platform. Its public REST API provides access to stories, comments, tags, and user profiles, returning JSON representations of community-submitted technology links, ranked and filtered by the community.
examples:
- key_count: 14
  name: Comment
  slug: comment
- key_count: 12
  name: Story
  slug: story
- key_count: 8
  name: Tag
  slug: tag
- key_count: 10
  name: User
  slug: user
finops:
- has_sources: false
  method: generated
  name: Finops
  primary_unit: ''
  service_category: ''
  slug: finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/lobsters.png
json_schemas:
- name: Comment
  property_count: 14
  slug: comment
- name: Story
  property_count: 12
  slug: story
- name: Tag
  property_count: 8
  slug: tag
- name: User
  property_count: 11
  slug: user
jsonld:
- class_count: 23
  name: Lobsters Context
  property_count: 0
  slug: lobsters
layout: provider
modified: '2026-06-13'
name: Lobsters
nav: Providers
network: true
overview: 'Lobsters publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Comments API, Stories API, Tags API, and 1 more. Tagged areas include Link Aggregation, Community, Technology, News, and Stories.


  The Lobsters catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Lobsters'' developer surface includes GitHub presence and 14 more developer resources.'
plans:
- name: Plans
  plan_count: 1
  slug: plans
random_paper: 38
rate_limits:
- limit_count: 0
  name: Rate Limits
  slug: rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Lobsters — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: lobsters-jsonschema-spectral-rules
score:
  band: thin
  composite: 27.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.6
      facet: regulatory
      mean: 15.1
      score: 19.1
      weight: 0.15
    base: 26.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.04
  coverage:
    artifact_dirs: 19
    catalog_earned: 45.3
    catalog_earned_first_party: 0.0
    catalog_gap: 69.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 4.3
    contract_governance: 9.8
    contract_quality: 59.9
    developer_ergonomics: 9.3
    discoverability: 57.1
    operational_transparency: 14.3
  previous_composite: 27.0
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/lobsters/lobsters-2026-06-20T184628.png
security:
- kind: domain-security
  name: Lobsters Domain Security
  slug: lobsters-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Lobsters Vulnerability Disclosure
  slug: lobsters-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: lobsters
tags:
- Link Aggregation
- Community
- Technology
- News
- Stories
- Comments
- Tags
website: https://www.lobste.rs/
---
