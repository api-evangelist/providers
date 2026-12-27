---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Paid · Self-serve signup
  onboarding: self-serve
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: negotiable
    cli: na
    consent_identity: false
    delegated_identity: documented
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.1
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 18
  human_in_the_loop: 0
  name: dotloop Agentic Access
  operation_count: 43
  slug: dotloop-agentic-access
  summary_line: 43 operations · 18 acting
api_count: 1
apis:
- baseURL: https://api-gateway.dotloop.com/public/v2
  baseurl_source: declared
  description: The authenticated dotloop account.
  name: dotloop Account API
  slug: dotloop-account-api
- baseURL: https://api-gateway.dotloop.com/public/v2
  baseurl_source: declared
  description: Read-only loop activity feed.
  name: dotloop Activities API
  slug: dotloop-activities-api
- baseURL: https://api-gateway.dotloop.com/public/v2
  baseurl_source: declared
  description: The authenticated user's contacts (address book).
  name: dotloop Contacts API
  slug: dotloop-contacts-api
- baseURL: https://api-gateway.dotloop.com/public/v2
  baseurl_source: declared
  description: Documents within a loop folder.
  name: dotloop Documents API
  slug: dotloop-documents-api
- baseURL: https://api-gateway.dotloop.com/public/v2
  baseurl_source: declared
  description: Folders that organize documents within a loop.
  name: dotloop Folders API
  slug: dotloop-folders-api
- baseURL: https://api-gateway.dotloop.com/public/v2
  baseurl_source: declared
  description: Structured detail fields of a loop.
  name: dotloop Loop Details API
  slug: dotloop-loop-details-api
- baseURL: https://api-gateway.dotloop.com/public/v2
  baseurl_source: declared
  description: Single-call loop creation facade.
  name: dotloop Loop It API
  slug: dotloop-loop-it-api
- baseURL: https://api-gateway.dotloop.com/public/v2
  baseurl_source: declared
  description: Reusable transaction blueprints under a profile.
  name: dotloop Loop Templates API
  slug: dotloop-loop-templates-api
- baseURL: https://api-gateway.dotloop.com/public/v2
  baseurl_source: declared
  description: Loops (real estate transactions).
  name: dotloop Loops API
  slug: dotloop-loops-api
- baseURL: https://api-gateway.dotloop.com/public/v2
  baseurl_source: declared
  description: Parties to a loop.
  name: dotloop Participants API
  slug: dotloop-participants-api
- baseURL: https://api-gateway.dotloop.com/public/v2
  baseurl_source: declared
  description: Individual, team, and brokerage profiles that scope loops.
  name: dotloop Profiles API
  slug: dotloop-profiles-api
- baseURL: https://api-gateway.dotloop.com/public/v2
  baseurl_source: declared
  description: Task lists and task items on a loop.
  name: dotloop Tasks API
  slug: dotloop-tasks-api
- baseURL: https://api-gateway.dotloop.com/public/v2
  baseurl_source: declared
  description: Webhook subscriptions and delivered events.
  name: dotloop Webhooks API
  slug: dotloop-webhooks-api
artifact_total: 35
collections:
- collection_type: open
  name: dotloop Public API v2 Account API
  slug: open-dotloop-account-api
- collection_type: open
  name: dotloop Public API v2 Account Activities API
  slug: open-dotloop-activities-api
- collection_type: open
  name: dotloop Public API v2 Account Contacts API
  slug: open-dotloop-contacts-api
- collection_type: open
  name: dotloop Public API v2 Account Documents API
  slug: open-dotloop-documents-api
- collection_type: open
  name: dotloop Public API v2 Account Folders API
  slug: open-dotloop-folders-api
- collection_type: open
  name: dotloop Public API v2 Account Loop Details API
  slug: open-dotloop-loop-details-api
- collection_type: open
  name: dotloop Public API v2 Account Loop It API
  slug: open-dotloop-loop-it-api
- collection_type: open
  name: dotloop Public API v2 Account Loop Templates API
  slug: open-dotloop-loop-templates-api
- collection_type: open
  name: dotloop Public API v2 Account Loops API
  slug: open-dotloop-loops-api
- collection_type: open
  name: dotloop Public API v2 Account Participants API
  slug: open-dotloop-participants-api
- collection_type: open
  name: dotloop Public API v2 Account Profiles API
  slug: open-dotloop-profiles-api
- collection_type: open
  name: dotloop Public API v2 Account Tasks API
  slug: open-dotloop-tasks-api
- collection_type: open
  name: dotloop Public API v2 Account Webhooks API
  slug: open-dotloop-webhooks-api
- collection_type: open
  name: dotloop Public API v2
  slug: open-dotloop
common:
- group: company
  title: ''
  type: Blog
  url: https://www.dotloop.com/blog/
- group: other
  href: https://artifacts.apis.io/dotloop/capabilities/dotloop-capability-edges.yml
  title: dotloop Business Capability Map
  type: CapabilityMap
  url: capabilities/dotloop-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/dotloop/agentic-access/dotloop-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/dotloop-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/dotloop/security/dotloop-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dotloop-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/dotloop/authentication/dotloop-authentication.yml
  title: ''
  type: Authentication
  url: authentication/dotloop-authentication.yml
- group: auth
  href: https://artifacts.apis.io/dotloop/scopes/dotloop-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/dotloop-scopes.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/dotloop
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/dotloop
- group: company
  title: ''
  type: Website
  url: https://www.dotloop.com
- group: docs
  title: ''
  type: Documentation
  url: https://dotloop.github.io/public-api/
- group: commercial
  href: https://artifacts.apis.io/dotloop/plans/dotloop-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/dotloop-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/dotloop/rate-limits/dotloop-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/dotloop-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/dotloop/finops/dotloop-finops.yml
  title: ''
  type: FinOps
  url: finops/dotloop-finops.yml
created: '2026-07-04'
description: dotloop is a real estate transaction management platform (owned by Zillow Group) that lets agents, teams, and brokerages create and manage transactions - called "loops" - end to end, including documents, e-signatures, tasks, participants, and compliance workflows. The dotloop Public API v2 is a documented, OAuth2-secured JSON REST API at https://api-gateway.dotloop.com/public/v2 that exposes accounts, profiles, loops and loop details, folders, documents, participants, tasks, activities, contacts, loop templates, and webhook subscriptions, plus a Loop-It facade for one-call loop creation.
finops:
- has_sources: true
  method: generated
  name: dotloop Finops
  primary_unit: ''
  service_category: Business Applications
  slug: dotloop-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/dotloop.png
layout: provider
modified: '2026-10-06'
name: dotloop
nav: Providers
network: true
overview: 'dotloop publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Account API, Activities API, Contacts API, and 10 more. Tagged areas include Real Estate, Transaction Management, Loops, Documents, and E-Signature.


  The dotloop catalog on APIs.io includes 1 Spectral governance ruleset.


  dotloop''s developer surface includes engineering blog, authentication, documentation, and 10 more developer resources.'
plans:
- name: dotloop Plans Pricing
  plan_count: 4
  slug: dotloop-plans-pricing
random_paper: 9
rate_limits:
- limit_count: 1
  name: dotloop Rate Limits
  slug: dotloop-rate-limits
rules:
- authorship: generated
  effective_rule_count: 100
  extends:
  - spectral:oas
  name: dotloop API Rules
  rule_count: 59
  severity_counts:
    error: 56
    hint: 0
    info: 1
    warn: 2
  slug: dotloop-rules
scopes:
- name: dotloop Scopes
  scope_count: 8
  slug: dotloop-scopes
  summary_line: 8 scopes · authorizationCode
score:
  band: thin
  composite: 30.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.45
      facet: regulatory
      mean: 15.1
      score: 18.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 30.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.47
  coverage:
    artifact_dirs: 18
    catalog_earned: 46.5
    catalog_earned_first_party: 0.0
    catalog_gap: 68.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 55.7
    developer_ergonomics: 30.2
    discoverability: 66.1
    operational_transparency: 9.5
  previous_composite: 30.5
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 13
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/dotloop/dotloop-2026-07-25T212314.png
security:
- kind: authentication
  name: dotloop Authentication
  slug: dotloop-authentication
  summary_line: oauth2 · 1 scheme
- kind: domain-security
  name: dotloop Domain Security
  slug: dotloop-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: dotloop
tags:
- Real Estate
- Transaction Management
- Loops
- Documents
- E-Signature
- Zillow Group
website: https://www.dotloop.com
---
