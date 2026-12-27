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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: verified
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 30.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 20
  human_in_the_loop: 0
  name: Follow Up Boss Agentic Access
  operation_count: 37
  slug: follow-up-boss-agentic-access
  summary_line: 37 operations · 20 acting
api_count: 1
apis:
- description: REST API for managing real estate leads, contacts, deals, notes, tasks, calls, text messages, events, and webhooks in Follow Up Boss. Authenticated with HTTP Basic using an API key issued from the Fol
  name: Follow Up Boss API
  slug: rest-api
- baseURL: https://api.followupboss.com/v1
  baseurl_source: declared
  description: The Calls API from Follow Up Boss — 2 operation(s) for calls.
  name: Follow Up Boss Calls API
  slug: follow-up-boss-calls-api
- baseURL: https://api.followupboss.com/v1
  baseurl_source: declared
  description: The Deals API from Follow Up Boss — 2 operation(s) for deals.
  name: Follow Up Boss Deals API
  slug: follow-up-boss-deals-api
- baseURL: https://api.followupboss.com/v1
  baseurl_source: declared
  description: The Events API from Follow Up Boss — 2 operation(s) for events.
  name: Follow Up Boss Events API
  slug: follow-up-boss-events-api
- baseURL: https://api.followupboss.com/v1
  baseurl_source: declared
  description: The Notes API from Follow Up Boss — 2 operation(s) for notes.
  name: Follow Up Boss Notes API
  slug: follow-up-boss-notes-api
- baseURL: https://api.followupboss.com/v1
  baseurl_source: declared
  description: The People API from Follow Up Boss — 5 operation(s) for people.
  name: Follow Up Boss People API
  slug: follow-up-boss-people-api
- baseURL: https://api.followupboss.com/v1
  baseurl_source: declared
  description: The Tasks API from Follow Up Boss — 2 operation(s) for tasks.
  name: Follow Up Boss Tasks API
  slug: follow-up-boss-tasks-api
- baseURL: https://api.followupboss.com/v1
  baseurl_source: declared
  description: The TextMessages API from Follow Up Boss — 2 operation(s) for textmessages.
  name: Follow Up Boss TextMessages API
  slug: follow-up-boss-textmessages-api
- baseURL: https://api.followupboss.com/v1
  baseurl_source: declared
  description: The Webhooks API from Follow Up Boss — 2 operation(s) for webhooks.
  name: Follow Up Boss Webhooks API
  slug: follow-up-boss-webhooks-api
artifact_total: 29
asyncapis:
- description: ''
  name: Follow Up Boss Webhooks
  slug: follow-up-boss-webhooks
collections:
- collection_type: open
  name: Follow Up Boss Calls API
  slug: open-follow-up-boss-calls-api
- collection_type: open
  name: Follow Up Boss Calls Deals API
  slug: open-follow-up-boss-deals-api
- collection_type: open
  name: Follow Up Boss Calls Events API
  slug: open-follow-up-boss-events-api
- collection_type: open
  name: Follow Up Boss Calls Notes API
  slug: open-follow-up-boss-notes-api
- collection_type: open
  name: Follow Up Boss Calls People API
  slug: open-follow-up-boss-people-api
- collection_type: open
  name: Follow Up Boss Calls Tasks API
  slug: open-follow-up-boss-tasks-api
- collection_type: open
  name: Follow Up Boss Calls TextMessages API
  slug: open-follow-up-boss-textmessages-api
- collection_type: open
  name: Follow Up Boss Calls Webhooks API
  slug: open-follow-up-boss-webhooks-api
- collection_type: open
  name: Follow Up Boss API
  slug: open-follow-up-boss
common:
- group: operate
  href: https://artifacts.apis.io/follow-up-boss/rate-limits/follow-up-boss-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/follow-up-boss-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/follow-up-boss/asyncapi/follow-up-boss-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/follow-up-boss-webhooks.yml
- group: design
  href: https://artifacts.apis.io/follow-up-boss/conventions/follow-up-boss-conventions.yml
  title: ''
  type: Conventions
  url: conventions/follow-up-boss-conventions.yml
- group: auth
  href: https://artifacts.apis.io/follow-up-boss/well-known/follow-up-boss-apps-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/follow-up-boss-apps-security.txt
- group: commercial
  href: https://artifacts.apis.io/follow-up-boss/plans/follow-up-boss-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/follow-up-boss-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/follow-up-boss/rules/follow-up-boss-rules.yml
  title: ''
  type: Spectral
  url: rules/follow-up-boss-rules.yml
- group: design
  href: https://artifacts.apis.io/follow-up-boss/vocabulary/follow-up-boss-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/follow-up-boss-vocabulary.yml
- group: agent
  href: https://artifacts.apis.io/follow-up-boss/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: design
  href: https://artifacts.apis.io/follow-up-boss/conformance/follow-up-boss-conformance.yml
  title: ''
  type: Conformance
  url: conformance/follow-up-boss-conformance.yml
- group: agent
  href: https://artifacts.apis.io/follow-up-boss/llms/follow-up-boss-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/follow-up-boss-llms.txt
- group: auth
  href: https://artifacts.apis.io/follow-up-boss/well-known/follow-up-boss-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/follow-up-boss-app-security.txt
- group: auth
  href: https://artifacts.apis.io/follow-up-boss/well-known/follow-up-boss-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/follow-up-boss-api-security.txt
- group: agent
  href: https://artifacts.apis.io/follow-up-boss/well-known/follow-up-boss-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/follow-up-boss-well-known.yml
- group: other
  href: https://artifacts.apis.io/follow-up-boss/hosts/follow-up-boss-hosts.yml
  title: ''
  type: Hosts
  url: hosts/follow-up-boss-hosts.yml
- group: build
  href: https://artifacts.apis.io/follow-up-boss/integrations/follow-up-boss-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/follow-up-boss-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/follow-up-boss/vendors/follow-up-boss-vendors.yml
  title: ''
  type: Vendors
  url: vendors/follow-up-boss-vendors.yml
- group: build
  href: https://artifacts.apis.io/follow-up-boss/packages/follow-up-boss-packages.yml
  title: ''
  type: SDKs
  url: packages/follow-up-boss-packages.yml
- group: build
  href: https://artifacts.apis.io/follow-up-boss/packages/follow-up-boss-packages.yml
  title: ''
  type: Packages
  url: packages/follow-up-boss-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.followupboss.com/legal-pages/terms-of-service
- group: start
  title: ''
  type: SignUp
  url: https://app.followupboss.com/signup/v2
- group: auth
  title: ''
  type: Security
  url: https://www.followupboss.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.followupboss.com/legal-pages/privacy-notice
- group: other
  href: https://artifacts.apis.io/follow-up-boss/capabilities/follow-up-boss-capability-edges.yml
  title: Follow Up Boss Business Capability Map
  type: CapabilityMap
  url: capabilities/follow-up-boss-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/follow-up-boss/agentic-access/follow-up-boss-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/follow-up-boss-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/follow-up-boss/security/follow-up-boss-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/follow-up-boss-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/follow-up-boss/security/follow-up-boss-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/follow-up-boss-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/follow-up-boss/authentication/follow-up-boss-authentication.yml
  title: ''
  type: Authentication
  url: authentication/follow-up-boss-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/FollowUpBoss
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/follow-up-boss
- group: company
  title: ''
  type: Website
  url: https://www.followupboss.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.followupboss.com
- group: commercial
  title: ''
  type: Pricing
  url: https://www.followupboss.com/pricing
- group: start
  title: ''
  type: Signup
  url: https://www.followupboss.com/free-trial
- group: operate
  title: ''
  type: Support
  url: https://help.followupboss.com
- group: operate
  title: ''
  type: StatusPage
  url: https://status.followupboss.com
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.followupboss.com/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://www.followupboss.com/blog
- group: docs
  title: ''
  type: APIReference
  url: https://docs.followupboss.com/reference
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.followupboss.com/reference/getting-started
- group: auth
  title: ''
  type: Authentication
  url: https://docs.followupboss.com/reference/authentication
created: '2026-05-11'
description: Follow Up Boss is a real estate CRM and lead management platform helping agents and teams capture leads from any source, automate follow-up via texts, emails, and calls, manage pipelines and deals, and track team performance. The Follow Up Boss REST API exposes resources such as people, notes, tasks, deals, calls, text messages, events, and webhooks, secured with HTTP Basic authentication using an API key obtained from the application's admin settings.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/follow-up-boss.png
layout: provider
modified: '2026-05-11'
name: Follow Up Boss
nav: Providers
network: true
overview: 'Follow Up Boss publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 9 APIs, including Calls API, Deals API, Events API, and 6 more. Tagged areas include Real Estate, CRM, Lead Management, Sales Automation, and Follow Up.


  The Follow Up Boss catalog on APIs.io includes 1 event-driven AsyncAPI specification and 1 Spectral governance ruleset.


  Follow Up Boss'' developer surface includes signup flow, authentication, documentation, pricing, support, engineering blog, API reference, and 33 more developer resources.'
plans:
- name: Follow Up Boss Plans Pricing
  plan_count: 7
  slug: follow-up-boss-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 8
  name: Follow Up Boss Rate Limits
  slug: follow-up-boss-rate-limits
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: Follow Up Boss API Rules
  rule_count: 47
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 1
  slug: follow-up-boss-rules
score:
  band: developing
  composite: 45.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.21
      facet: regulatory
      mean: 15.1
      score: 29.8
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 43.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.02
  coverage:
    artifact_dirs: 29
    catalog_earned: 66.8
    catalog_earned_first_party: 24.0
    catalog_gap: 48.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 22.0
    contract_quality: 11.4
    developer_ergonomics: 54.0
    discoverability: 83.9
    operational_transparency: 50.0
  previous_composite: 45.0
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
    score: 29.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/follow-up-boss/follow-up-boss-2026-06-20T181354.png
security:
- kind: authentication
  name: Follow Up Boss Authentication
  slug: follow-up-boss-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Follow Up Boss Domain Security
  slug: follow-up-boss-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Follow Up Boss Vulnerability Disclosure
  slug: follow-up-boss-vulnerability-disclosure
  summary_line: security.txt · contact published
skill_count: 3
skills:
- name: follow-up-boss-create-and-retrieve-person
  slug: follow-up-boss-create-and-retrieve-person
  url: https://artifacts.apis.io/follow-up-boss/skills/follow-up-boss-create-and-retrieve-person.md
- name: follow-up-boss-create-task
  slug: follow-up-boss-create-task
  url: https://artifacts.apis.io/follow-up-boss/skills/follow-up-boss-create-task.md
- name: follow-up-boss-deal-create-and-retrieve
  slug: follow-up-boss-deal-create-and-retrieve
  url: https://artifacts.apis.io/follow-up-boss/skills/follow-up-boss-deal-create-and-retrieve.md
slug: follow-up-boss
tags:
- Real Estate
- CRM
- Lead Management
- Sales Automation
- Follow Up
- Pipeline Management
website: https://www.followupboss.com
---
