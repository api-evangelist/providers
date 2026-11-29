---
access_model:
  confidence: high
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-native
  dimensions:
    agent_card: false
    agent_skills: unknown
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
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
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: verified
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 47.2
  scored_at: '2026-11-28'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Xproapi Agentic Access
  operation_count: 19
  slug: xproapi-agentic-access
  summary_line: 19 operations
api_count: 2
apis:
- baseURL: https://xproapi.com/api
  baseurl_source: spec
  description: The default API from Xproapi — 2 operation(s) for default.
  name: Xproapi Default API
  slug: xproapi-default-api
- baseURL: https://xproapi.com/api
  baseurl_source: spec
  description: The Follow, Followings API from Xproapi — 3 operation(s) for follow, followings.
  name: Xproapi Follow, Followings API
  slug: xproapi-follow-followings-api
- baseURL: https://xproapi.com/api
  baseurl_source: spec
  description: The Tweet Activity API from Xproapi — 8 operation(s) for tweet activity.
  name: Xproapi Tweet Activity API
  slug: xproapi-tweet-activity-api
- baseURL: https://xproapi.com/api
  baseurl_source: spec
  description: The Tweets API from Xproapi — 1 operation(s) for tweets.
  name: Xproapi Tweets API
  slug: xproapi-tweets-api
- baseURL: https://xproapi.com/api
  baseurl_source: spec
  description: The Users API from Xproapi — 5 operation(s) for users.
  name: Xproapi Users API
  slug: xproapi-users-api
- baseURL: https://xproapi.com/api
  baseurl_source: declared
  description: Accounts that follow a user, newest first.
  name: Xproapi Followers API
  slug: xproapi-followers-api
- baseURL: https://xproapi.com/api
  baseurl_source: declared
  description: Accounts a user follows, newest first.
  name: Xproapi Following API
  slug: xproapi-following-api
- baseURL: https://xproapi.com/api
  baseurl_source: declared
  description: Tweets by others that mention a user.
  name: Xproapi Mentions API
  slug: xproapi-mentions-api
artifact_total: 20
asyncapis:
- description: ''
  name: Xproapi Webhooks
  slug: xproapi-webhooks
common:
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
- group: other
  href: https://artifacts.apis.io/xproapi/overlays/xproapi-default-api-certification-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/xproapi-default-api-certification-overlay.yaml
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
created: '2026-10-14'
description: Xproapi provides a developer API that monitors X (formerly Twitter) accounts, tracking who they follow and who follows them. It offers daily checks, alerts via Telegram, Discord, or email, and delivers follower/following data through a RESTful API. The service includes pricing tiers, a blog with updates, and clear terms and privacy policies.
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
modified: '2026-10-14'
name: Xproapi
nav: Providers
network: true
overview: 'Xproapi publishes 2 API contracts, indexed on the [APIs.io](https://apis.io/) network as 8 APIs, including Default API, Follow, Followings API, Tweet Activity API, and 5 more. Tagged areas include Company, X, Social, Monitoring, and Data.


  The Xproapi catalog on APIs.io includes 1 event-driven AsyncAPI specification, 1 JSON-LD context, and 1 Spectral governance ruleset.


  Xproapi''s developer surface includes authentication, API reference, pricing, engineering blog, getting-started guide, documentation, and 32 more developer resources.'
plans:
- name: Xproapi Plans Pricing
  plan_count: 8
  slug: xproapi-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 2
  name: Xproapi Rate Limits
  slug: xproapi-rate-limits
rules:
- authorship: generated
  effective_rule_count: 96
  extends:
  - spectral:oas
  name: Xproapi API Rules
  rule_count: 55
  severity_counts:
    error: 51
    hint: 0
    info: 1
    warn: 3
  slug: xproapi-rules
score:
  band: strong
  composite: 62.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.3
      facet: regulatory
      mean: 15.1
      score: 30.4
      weight: 0.15
    base: 60.17
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 62.46
  coverage:
    artifact_dirs: 33
    catalog_earned: 72.8
    catalog_earned_first_party: 20.0
    catalog_gap: 42.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 72.3
    contract_governance: 22.0
    contract_quality: 70.1
    developer_ergonomics: 56.4
    discoverability: 71.4
    operational_transparency: 54.8
  previous_composite: 62.5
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
    score: 30.4
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/xproapi/xproapi-2026-11-03T150311.png
security:
- kind: authentication
  name: Xproapi Authentication
  slug: xproapi-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Xproapi Domain Security
  slug: xproapi-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Xproapi Vulnerability Disclosure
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
