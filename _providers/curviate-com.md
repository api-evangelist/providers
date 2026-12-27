---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  band_gated_from: agent-native
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: verified
    event_surface_described: verified
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: paginated
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: verified
    ratelimit_headers_declared: full
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 60.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Agent-native LinkedIn infrastructure API.
  name: Curviate API
  slug: curviate-api
- baseURL: https://api.curviate.com
  baseurl_source: declared
  description: Manage connected professional network accounts, list, inspect, update, and disconnect.
  name: curviate-com Accounts API
  slug: curviate-com-accounts-api
- baseURL: https://api.curviate.com
  baseurl_source: declared
  description: Connect and re-authenticate professional network accounts, hosted links, direct credential/cookie sign-in, verification checkpoints, and connect-session status.
  name: curviate-com Auth API
  slug: curviate-com-auth-api
- baseURL: https://api.curviate.com
  baseurl_source: declared
  description: Comment on posts and manage comments, comment on a post, reply to a comment, update or delete a comment, list a user's comments and a comment's replies, and list, add, or remove comment reactions.
  name: curviate-com Comments API
  slug: curviate-com-comments-api
- baseURL: https://api.curviate.com
  baseurl_source: declared
  description: 'Read, search, and reply in a company page''s admin message inbox: list conversations, retrieve one, read a thread''s messages, filter by topic or unread, and reply to a conversation as the page.'
  name: 'curviate-com Companies: Inbox API'
  slug: curviate-com-companies-inbox-api
- baseURL: https://api.curviate.com
  baseurl_source: declared
  description: Look up a company profile and its employees, posts, jobs, followers, and the connections invitable to follow it.
  name: 'curviate-com Companies: Profile API'
  slug: curviate-com-companies-profile-api
- baseURL: https://api.curviate.com
  baseurl_source: declared
  description: 'Prepare posts before publishing: create, edit, list, move between accounts and delete Drafts with their media, publish one now, and list the publish records of posts published through Curviate.'
  name: curviate-com Drafts API
  slug: curviate-com-drafts-api
- baseURL: https://api.curviate.com
  baseurl_source: declared
  description: Read the connected account's home feed as agent-actionable posts, ranked or reverse-chronological.
  name: curviate-com Feed API
  slug: curviate-com-feed-api
- baseURL: https://api.curviate.com
  baseurl_source: declared
  description: Follow and unfollow professional-network users, and list a user's followers or who they follow.
  name: curviate-com Following API
  slug: curviate-com-following-api
- baseURL: https://api.curviate.com
  baseurl_source: declared
  description: List the groups a member belongs to, look up a group's detail, and browse or search a group's members.
  name: curviate-com Groups API
  slug: curviate-com-groups-api
- baseURL: https://api.curviate.com
  baseurl_source: declared
  description: Send, list, withdraw, accept, and decline connect-requests on the professional network.
  name: curviate-com Invites API
  slug: curviate-com-invites-api
- baseURL: https://api.curviate.com
  baseurl_source: declared
  description: Retrieve a public job posting's full detail by id.
  name: curviate-com Jobs API
  slug: curviate-com-jobs-api
- baseURL: https://api.curviate.com
  baseurl_source: declared
  description: Send messages, manage conversations, track message threads with connections, and search your inbox.
  name: curviate-com Messaging API
  slug: curviate-com-messaging-api
- baseURL: https://api.curviate.com
  baseurl_source: declared
  description: Read the connected account's notifications, and delete or mute a notification card.
  name: curviate-com Notifications API
  slug: curviate-com-notifications-api
- baseURL: https://api.curviate.com
  baseurl_source: declared
  description: 'Read, publish, and delete posts, and react to them: get a post, list a user''s posts (your own or another''s), create or delete a post, list and add reactions, list a user''s reactions, and remove a reac'
  name: curviate-com Posts API
  slug: curviate-com-posts-api
- baseURL: https://api.curviate.com
  baseurl_source: declared
  description: Manage the full job-posting lifecycle and review talent-pool applicants.
  name: 'curviate-com Recruiter: Jobs API'
  slug: curviate-com-recruiter-jobs-api
- baseURL: https://api.curviate.com
  baseurl_source: declared
  description: Start Recruiter InMail conversations.
  name: 'curviate-com Recruiter: Messaging API'
  slug: curviate-com-recruiter-messaging-api
- baseURL: https://api.curviate.com
  baseurl_source: declared
  description: Manage hiring projects and their candidate pipeline.
  name: 'curviate-com Recruiter: Projects API'
  slug: curviate-com-recruiter-projects-api
- baseURL: https://api.curviate.com
  baseurl_source: declared
  description: Resolve filter parameters and search people, the talent pool, or a pasted search URL.
  name: 'curviate-com Recruiter: Search API'
  slug: curviate-com-recruiter-search-api
- baseURL: https://api.curviate.com
  baseurl_source: declared
  description: Look up a Recruiter-enriched member profile.
  name: 'curviate-com Recruiter: User Profile API'
  slug: curviate-com-recruiter-user-profile-api
- baseURL: https://api.curviate.com
  baseurl_source: declared
  description: 'Read and configure an account''s safety limits: per-budget-row ceilings and bands, counting windows, enforcement posture, the activity window, warm-up state and character caps. Every number is seeded c'
  name: curviate-com Safety API
  slug: curviate-com-safety-api
- baseURL: https://api.curviate.com
  baseurl_source: declared
  description: Manage saved account and lead lists, list, browse, and save into them.
  name: 'curviate-com Sales Navigator: Lists API'
  slug: curviate-com-sales-navigator-lists-api
- baseURL: https://api.curviate.com
  baseurl_source: declared
  description: Start Sales Navigator InMail conversations.
  name: 'curviate-com Sales Navigator: Messaging API'
  slug: curviate-com-sales-navigator-messaging-api
- baseURL: https://api.curviate.com
  baseurl_source: declared
  description: Resolve filter parameters and search people, companies, or a pasted search URL.
  name: 'curviate-com Sales Navigator: Search API'
  slug: curviate-com-sales-navigator-search-api
- baseURL: https://api.curviate.com
  baseurl_source: declared
  description: Look up a Sales Navigator-enriched member profile.
  name: 'curviate-com Sales Navigator: User Profile API'
  slug: curviate-com-sales-navigator-user-profile-api
- baseURL: https://api.curviate.com
  baseurl_source: declared
  description: Search for people, companies, posts, jobs, groups, and services across the professional network.
  name: curviate-com Search API
  slug: curviate-com-search-api
- baseURL: https://api.curviate.com
  baseurl_source: declared
  description: 'Buy or manage the seats a workspace''s subscription holds: add seats, and schedule or revert a seat''s cancellation. Use GET /v1/accounts/seats to find a free seat to connect an account into.'
  name: curviate-com Seats API
  slug: curviate-com-seats-api
- baseURL: https://api.curviate.com
  baseurl_source: declared
  description: 'Look up and manage professional-network user profiles, retrieve a profile, update your own, list connections, list the pages the account administers, check InMail credit balance, and endorse a skill; '
  name: curviate-com Users API
  slug: curviate-com-users-api
- baseURL: https://api.curviate.com
  baseurl_source: declared
  description: Register and manage webhooks that deliver real-time account events, and read the events an account received in the last 24 hours whether or not any webhook was subscribed to them.
  name: curviate-com Webhooks API
  slug: curviate-com-webhooks-api
artifact_total: 33
asyncapis:
- description: ''
  name: Curviate Com Webhooks
  slug: curviate-com-webhooks
common:
- group: other
  href: https://artifacts.apis.io/curviate-com/capabilities/curviate-com-capability-edges.yml
  title: curviate-com Business Capability Map
  type: CapabilityMap
  url: capabilities/curviate-com-capability-edges.yml
- group: commercial
  href: https://artifacts.apis.io/curviate-com/plans/curviate-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/curviate-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/curviate-com/asyncapi/curviate-com-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/curviate-com-webhooks.yml
- group: design
  href: https://artifacts.apis.io/curviate-com/conventions/curviate-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/curviate-com-conventions.yml
- group: auth
  href: https://artifacts.apis.io/curviate-com/authentication/curviate-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/curviate-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/curviate-com/conformance/curviate-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/curviate-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/curviate-com/llms/curviate-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/curviate-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/curviate-com/well-known/curviate-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/curviate-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/curviate-com/hosts/curviate-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/curviate-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/curviate-com/packages/curviate-com-packages.yml
  title: ''
  type: Packages
  url: packages/curviate-com-packages.yml
- group: design
  title: ''
  type: Webhooks
  url: https://curviate.com/resources/webhooks
- group: commercial
  title: ''
  type: TermsOfService
  url: https://curviate.com/terms
- group: build
  title: ''
  type: SDKs
  url: https://curviate.com/product/sdk
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://curviate.com/privacy
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.curviate.com/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.curviate.com/reference/mcp/quickstart
- group: docs
  title: ''
  type: APIReference
  url: https://docs.curviate.com/reference
- group: auth
  href: https://artifacts.apis.io/curviate-com/security/curviate-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/curviate-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://curviate.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.curviate.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.curviate.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://curviate.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://curviate.com/blog
- group: commercial
  href: https://artifacts.apis.io/curviate-com/terms/curviate-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/curviate-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/curviate-com/privacy/curviate-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/curviate-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/curviate-com/eligibility/curviate-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/curviate-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/curviate-com/ai-preferences/curviate-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/curviate-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/curviate-com/data-license/curviate-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/curviate-com-data-license.yml
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://curviate.com/.well-known/skills/index.json
created: '2026-10-30'
description: Curviate provides a LinkedIn API for AI agents, offering REST, CLI, MCP and SDK interfaces. It enables agents to access LinkedIn data such as profiles, companies, jobs, posts, and messaging, with built-in caching, rate limits, and webhooks for real‑time events. The platform includes a CLI tool, SDKs for multiple languages, and an MCP agent‑native interface, all documented with an OpenAPI spec. Curviate aims to simplify building AI‑driven LinkedIn integrations while ensuring safety and compliance.
image: https://curviate.com/curviate-og-1200x630.png
layout: provider
modified: '2026-10-30'
name: curviate-com
nav: Providers
network: true
overview: 'curviate-com publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 29 APIs, including Curviate API, Accounts API, Auth API, and 26 more. Tagged areas include Artificial Intelligence, LinkedIn, Automation, and Agents.


  The curviate-com catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  curviate-com''s developer surface includes authentication, changelog, getting-started guide, API reference, documentation, pricing, engineering blog, and 22 more developer resources.'
plans:
- name: curviate-com Plans Pricing
  plan_count: 2
  slug: curviate-com-plans-pricing
random_paper: 31
score:
  band: developing
  composite: 51.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 51.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 51.21
  coverage:
    artifact_dirs: 30
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 18.2
    contract_quality: 61.7
    developer_ergonomics: 64.4
    discoverability: 66.7
    operational_transparency: 21.4
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 51.2
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 28
    mcp: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/curviate-com/curviate-com-2026-11-03T125918.png
security:
- kind: authentication
  name: curviate-com Authentication
  slug: curviate-com-authentication
  summary_line: 3 schemes
- kind: domain-security
  name: curviate-com Domain Security
  slug: curviate-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: curviate-com
tags:
- Artificial Intelligence
- LinkedIn
- Automation
- Agents
website: https://curviate.com/
---
