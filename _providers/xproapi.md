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
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: verified
    idempotency: na
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 45.1
  scored_at: '2026-12-12'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Xproapi.com Agentic Access
  operation_count: 19
  slug: xproapi-agentic-access
  summary_line: 19 operations
api_count: 2
apis:
- baseURL: https://xproapi.com/api
  baseurl_source: declared
  description: Replies, quotes, retweeters, thread context and long-form articles for a tweet.
  name: Xproapi.com Tweet Activity API
  slug: xproapi-tweet-activity-api
- baseURL: https://xproapi.com/api
  baseurl_source: declared
  description: A user's latest tweets and full timeline, tweets by ID, and advanced tweet search with X search operators.
  name: Xproapi.com Tweets API
  slug: xproapi-tweets-api
- baseURL: https://xproapi.com/api
  baseurl_source: declared
  description: Look up public X user profiles by username or numeric ID, in batches, with the About panel, and search users.
  name: Xproapi.com Users API
  slug: xproapi-users-api
- baseURL: https://xproapi.com/api
  baseurl_source: declared
  description: Accounts that follow an X user, newest first, paged with a cursor.
  name: Xproapi.com Followers API
  slug: xproapi-followers-api
- baseURL: https://xproapi.com/api
  baseurl_source: declared
  description: Accounts an X user follows, newest first, paged with a cursor.
  name: Xproapi.com Following API
  slug: xproapi-following-api
- baseURL: https://xproapi.com/api
  baseurl_source: declared
  description: Tweets by others that mention an X user.
  name: Xproapi.com Mentions API
  slug: xproapi-mentions-api
- baseURL: https://xproapi.com/api
  baseurl_source: declared
  description: The Default API from Xproapi.com, for default.
  name: Xproapi.com Default API
  slug: xproapi-default-api
- baseURL: https://xproapi.com/api
  baseurl_source: declared
  description: The Follow, Followings API from Xproapi.com, for follow, followings.
  name: Xproapi.com Follow, Followings API
  slug: xproapi-follow-followings-api
artifact_total: 20
asyncapis:
- description: ''
  name: Xproapi Webhooks
  slug: xproapi-webhooks
common:
- group: other
  href: https://artifacts.apis.io/xproapi/capabilities/xproapi-capability-edges.yml
  title: ''
  type: CapabilityMap
  url: capabilities/xproapi-capability-edges.yml
- group: operate
  href: https://artifacts.apis.io/xproapi/changelog/xproapi-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/xproapi-changelog.yml
- group: other
  href: https://artifacts.apis.io/xproapi/overlays/xproapi-tweet-activity-api-certification-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/xproapi-tweet-activity-api-certification-overlay.yaml
- group: operate
  title: ''
  type: ChangeLog
  url: https://xproapi.com/changelog/
- group: operate
  href: https://artifacts.apis.io/xproapi/rate-limits/xproapi-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/xproapi-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/xproapi/plans/xproapi-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/xproapi-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/xproapi/json-ld/xproapi-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/xproapi-context.jsonld
- group: design
  href: https://artifacts.apis.io/xproapi/vocabulary/xproapi-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/xproapi-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/xproapi/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/xproapi/data-model/xproapi-data-model.yml
  title: ''
  type: DataModel
  url: data-model/xproapi-data-model.yml
- group: design
  href: https://artifacts.apis.io/xproapi/conventions/xproapi-conventions.yml
  title: ''
  type: Conventions
  url: conventions/xproapi-conventions.yml
- group: auth
  href: https://artifacts.apis.io/xproapi/authentication/xproapi-authentication.yml
  title: ''
  type: Authentication
  url: authentication/xproapi-authentication.yml
- group: design
  href: https://artifacts.apis.io/xproapi/errors/xproapi-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/xproapi-problem-types.yml
- group: auth
  href: https://artifacts.apis.io/xproapi/well-known/xproapi-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/xproapi-security.txt
- group: agent
  href: https://artifacts.apis.io/xproapi/well-known/xproapi-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/xproapi-well-known.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://xproapi.com/status/
- group: auth
  title: ''
  type: Security
  url: https://xproapi.com/security/
- group: docs
  title: ''
  type: APIReference
  url: https://xproapi.com/docs/reference/
- group: auth
  href: https://artifacts.apis.io/xproapi/security/xproapi-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/xproapi-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/xproapi/agentic-access/xproapi-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/xproapi-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/xproapi/rules/xproapi-rules.yml
  title: ''
  type: Spectral
  url: rules/xproapi-rules.yml
- group: design
  href: https://artifacts.apis.io/xproapi/asyncapi/xproapi-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/xproapi-webhooks.yml
- group: design
  href: https://artifacts.apis.io/xproapi/conformance/xproapi-conformance.yml
  title: ''
  type: Conformance
  url: conformance/xproapi-conformance.yml
- group: agent
  href: https://artifacts.apis.io/xproapi/llms/xproapi-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/xproapi-llms.txt
- group: other
  href: https://artifacts.apis.io/xproapi/hosts/xproapi-hosts.yml
  title: ''
  type: Hosts
  url: hosts/xproapi-hosts.yml
- group: other
  href: https://artifacts.apis.io/xproapi/vendors/xproapi-vendors.yml
  title: ''
  type: Vendors
  url: vendors/xproapi-vendors.yml
- group: build
  href: https://artifacts.apis.io/xproapi/packages/xproapi-packages.yml
  title: ''
  type: Packages
  url: packages/xproapi-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://xproapi.com/terms
- group: build
  title: ''
  type: SDKs
  url: https://xproapi.com/sdks/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://xproapi.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://xproapi.com/pricing
- group: start
  title: ''
  type: Login
  url: https://xproapi.com/login/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Xproapi-LLC
- group: company
  title: ''
  type: Blog
  url: https://xproapi.com/blog/
- group: start
  title: ''
  type: GettingStarted
  url: https://xproapi.com/blog/getting-started-track-your-first-x-account-in-five-minutes
- group: auth
  href: https://artifacts.apis.io/xproapi/security/xproapi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/xproapi-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://xproapi.com
- group: docs
  title: ''
  type: Documentation
  url: https://xproapi.com/docs
- group: commercial
  href: https://artifacts.apis.io/xproapi/terms/xproapi-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/xproapi-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/xproapi/privacy/xproapi-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/xproapi-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/xproapi/eligibility/xproapi-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/xproapi-eligibility.yml
- group: operate
  title: ''
  type: FAQ
  url: https://xproapi.com/faq/
created: '2026-10-14'
description: 'Xproapi.com is an independent, developer-focused REST API for public X (formerly Twitter) data: user profiles by username or numeric ID, followers and following lists, user timelines, tweets by ID, mentions, advanced search, replies, quotes, retweeters, threads and articles, all as JSON, authenticated with an X-API-Key header and billed pay-as-you-go in credits per result returned. Its web app also tracks X accounts daily and alerts by email, Telegram or Discord when they gain followers or follow someone new. It reads public data only and is not affiliated with X Corp.'
json_schemas:
- name: Tweet
  property_count: 25
  slug: xproapi-tweet
- name: User
  property_count: 12
  slug: xproapi-user
jsonld:
- class_count: 3
  name: Xproapi Context
  property_count: 38
  slug: xproapi-context
layout: provider
modified: '2026-12-03'
name: Xproapi.com
nav: Providers
network: true
overview: 'Xproapi.com publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Tweet Activity API, Tweets API, Users API, and 5 more. Tagged areas include Company, X, Social, Monitoring, and Data.


  The Xproapi.com catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Xproapi.com''s developer surface includes changelog, authentication, API reference, pricing, engineering blog, getting-started guide, documentation, and 35 more developer resources.'
plans:
- name: Xproapi.com Plans Pricing
  plan_count: 9
  slug: xproapi-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 2
  name: Xproapi.com Rate Limits
  slug: xproapi-rate-limits
rules:
- authorship: generated
  effective_rule_count: 116
  extends:
  - spectral:oas
  name: Xproapi.com API Rules
  rule_count: 75
  severity_counts:
    error: 71
    hint: 0
    info: 1
    warn: 3
  slug: xproapi-rules
score:
  band: exemplar
  composite: 66.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.3
      facet: regulatory
      mean: 15.1
      score: 30.4
      weight: 0.15
    base: 64.38
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 66.68
  coverage:
    artifact_dirs: 35
    catalog_earned: 77.8
    catalog_earned_first_party: 20.0
    catalog_gap: 37.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: -0.9
  facets:
    access_clarity: 72.3
    contract_governance: 22.0
    contract_quality: 77.0
    developer_ergonomics: 55.1
    discoverability: 80.4
    operational_transparency: 69.0
  previous_composite: 67.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 87.5
      total: 8
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.4
  schema_version: 0.35.0
  scored_at: '2026-12-12'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/xproapi/xproapi-2026-11-03T150311.png
security:
- kind: authentication
  name: Xproapi.com Authentication
  slug: xproapi-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Xproapi.com Domain Security
  slug: xproapi-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Xproapi.com Vulnerability Disclosure
  slug: xproapi-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 1
skills:
- name: userinfo
  slug: xproapi-userinfo
slug: xproapi
tags:
- Company
- X
- Social
- Monitoring
- Data
website: https://xproapi.com
---
