---
access_model:
  confidence: high
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: false
    consent_identity: signal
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
    protected_resource_metadata: verified
    rate_limit_signal: verified
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 40.8
  scored_at: '2026-12-20'
agentic_access:
- acting_count: 44
  human_in_the_loop: 0
  name: redditapis-com Agentic Access
  operation_count: 148
  slug: redditapis-com-agentic-access
  summary_line: 148 operations · 44 acting
api_count: 1
apis:
- description: Redditapis provides a hosted REST API for Reddit data, supporting read, search, posting, voting, direct messages and monitoring.
  name: Redditapis API
  slug: redditapis-api
- baseURL: https://api.redditapis.com
  baseurl_source: declared
  description: Read your account balance, usage, and payment history. Free.
  name: redditapis-com Account API
  slug: redditapis-com-account-api
- baseURL: https://api.redditapis.com
  baseurl_source: declared
  description: Log in with a username + password to obtain the session cookies used by write, vote, profile, and DM actions.
  name: redditapis-com Auth API
  slug: redditapis-com-auth-api
- baseURL: https://api.redditapis.com
  baseurl_source: declared
  description: Send DMs and read the logged-in account's DM threads and messages.
  name: redditapis-com Direct Messages API
  slug: redditapis-com-direct-messages-api
- baseURL: https://api.redditapis.com
  baseurl_source: declared
  description: 'Send a bug, idea or missing-capability report to the RedditAPIs team and read its status later. Built for AI agents: the official MCP server drafts reports locally and sends them only after the user r'
  name: redditapis-com Feedback API
  slug: redditapis-com-feedback-api
- baseURL: https://api.redditapis.com
  baseurl_source: declared
  description: Subreddit post listings and full-text search across posts, communities, comments, media, and users.
  name: redditapis-com Listings & Search API
  slug: redditapis-com-listings-search-api
- baseURL: https://api.redditapis.com
  baseurl_source: declared
  description: Manage monitors that watch subreddits, or all of Reddit at once, for matching posts and push them to a webhook, plus register/test/delete webhooks and read delivery history. Billed as a flat monthly p
  name: redditapis-com Monitoring API
  slug: redditapis-com-monitoring-api
- baseURL: https://api.redditapis.com
  baseurl_source: declared
  description: Single post details and full comment trees.
  name: redditapis-com Posts API
  slug: redditapis-com-posts-api
- baseURL: https://api.redditapis.com
  baseurl_source: declared
  description: Update the logged-in account's bio, display name, avatar, and banner.
  name: redditapis-com Profile API
  slug: redditapis-com-profile-api
- baseURL: https://api.redditapis.com
  baseurl_source: declared
  description: Public user profiles and recent comments.
  name: redditapis-com Users API
  slug: redditapis-com-users-api
- baseURL: https://api.redditapis.com
  baseurl_source: declared
  description: Post comments and cast votes on behalf of a logged-in account.
  name: redditapis-com Write API
  slug: redditapis-com-write-api
artifact_total: 20
common:
- group: other
  href: https://artifacts.apis.io/redditapis-com/capabilities/redditapis-com-capability-edges.yml
  title: redditapis-com Business Capability Map
  type: CapabilityMap
  url: capabilities/redditapis-com-capability-edges.yml
- group: operate
  href: https://artifacts.apis.io/redditapis-com/rate-limits/redditapis-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/redditapis-com-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/redditapis-com/plans/redditapis-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/redditapis-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/redditapis-com/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: operate
  href: https://artifacts.apis.io/redditapis-com/changelog/redditapis-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/redditapis-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/redditapis-com/conventions/redditapis-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/redditapis-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/redditapis-com/authentication/redditapis-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/redditapis-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/redditapis-com/conformance/redditapis-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/redditapis-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/redditapis-com/llms/redditapis-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/redditapis-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/redditapis-com/well-known/redditapis-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/redditapis-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/redditapis-com/hosts/redditapis-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/redditapis-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/redditapis-com/vendors/redditapis-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/redditapis-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/redditapis-com/packages/redditapis-com-packages.yml
  title: ''
  type: Packages
  url: packages/redditapis-com-packages.yml
- group: start
  title: ''
  type: SignUp
  url: https://www.redditapis.com/signup
- group: build
  title: ''
  type: SDKs
  url: https://www.redditapis.com/sdk
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.redditapis.com/privacy-and-data-handling
- group: company
  title: ''
  type: Newsroom
  url: https://www.redditapis.com/press
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.redditapis.com/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://www.redditapis.com/quickstart
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.redditapis.com\
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/redditapis
- group: auth
  href: https://artifacts.apis.io/redditapis-com/security/redditapis-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/redditapis-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://redditapis.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.redditapis.com/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://www.redditapis.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.redditapis.com/blogs
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.redditapis.com/terms-of-service
- group: other
  href: https://artifacts.apis.io/redditapis-com/privacy/redditapis-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/redditapis-com-privacy-policy.yml
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/redditapis/redditapis-skills
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://docs.redditapis.com/openapi.json
  - status: 401
    url: https://api.redditapis.com/mcp
  - status: 401
    url: https://api.redditapis.com/api/graphql
  - status: 200
    url: https://redditapis.com/
  reason: partner-login
  state: gated
created: '2026-10-31'
description: Redditapis.com provides a hosted, pay‑per‑call REST API for Reddit data, enabling reading, posting, voting, and direct messaging without the need for Reddit’s OAuth app review or subscription. The service offers transparent pricing starting at $0.0015 per call, free starter credits, and a simple bearer‑token authentication model. It is operated by an independent developer team, not affiliated with Reddit Inc., and aims to give developers immediate access to Reddit’s functionality for AI agents, bots, and applications.
finops:
- has_sources: true
  method: derived
  name: redditapis-com Finops
  primary_unit: ''
  service_category: ''
  slug: redditapis-com-finops
  template: true
image: https://www.redditapis.com/og.png
jsonld:
- class_count: 1
  name: Redditapis Com Context
  property_count: 6
  slug: redditapis-com-context
layout: provider
modified: '2026-10-31'
name: redditapis-com
nav: Providers
network: true
overview: 'redditapis-com publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 11 APIs, including Account API, Auth API, Direct Messages API, and 8 more. Tagged areas include Company, Reddit, Pay-per-call, and Artificial Intelligence.


  The redditapis-com catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  redditapis-com''s developer surface includes changelog, authentication, signup flow, getting-started guide, documentation, pricing, engineering blog, and 22 more developer resources.'
plans:
- name: redditapis-com Plans Pricing
  plan_count: 16
  slug: redditapis-com-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 3
  name: redditapis-com Rate Limits
  slug: redditapis-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 60
  extends:
  - spectral:oas
  name: redditapis-com API Rules
  rule_count: 19
  severity_counts:
    error: 15
    hint: 0
    info: 1
    warn: 3
  slug: redditapis-com-rules
score:
  band: strong
  composite: 56.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.66
      facet: regulatory
      mean: 15.1
      score: 19.5
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 56.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 56.82
  coverage:
    artifact_dirs: 40
    catalog_earned: 65.5
    catalog_earned_first_party: 24.0
    catalog_gap: 49.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.3
  facets:
    access_clarity: 66.0
    contract_governance: 31.8
    contract_quality: 61.7
    developer_ergonomics: 52.8
    discoverability: 76.8
    operational_transparency: 47.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 56.5
  provenance:
    agentic_access: derived
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 10
    mcp: derived
    skills: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 2
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.5
  schema_version: 0.42.1
  scored_at: '2026-12-20'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/redditapis-com/redditapis-com-2026-11-03T142101.png
security:
- kind: authentication
  name: redditapis-com Authentication
  slug: redditapis-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: redditapis-com Domain Security
  slug: redditapis-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
skill_count: 1
skills:
- name: redditapis-com-search
  slug: redditapis-com-search
slug: redditapis-com
tags:
- Company
- Reddit
- Pay-per-call
- Artificial Intelligence
website: https://redditapis.com/
---
