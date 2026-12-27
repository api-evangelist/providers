---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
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
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 11.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'The public WordPress REST API (wp-json) of the Next Big Idea Club website at nextbigideaclub.com: the route index of the site''s content management system, catalogued as one site surface rather than as'
  name: Next Big Idea Club Website (WordPress REST)
  slug: nextbigideaclub-com-website-wordpress-rest
artifact_total: 4
common:
- group: other
  href: https://artifacts.apis.io/next-big-idea-club/overlays/next-big-idea-club-members-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/next-big-idea-club-members-overlay.yaml
- group: company
  title: ''
  type: Website
  url: https://nextbigideaclub.com/
- group: start
  title: ''
  type: Login
  url: https://nextbigideaclub.com/login/
- group: operate
  title: ''
  type: Support
  url: https://nextbigideaclub.com/faqs/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://nextbigideaclub.com/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://nextbigideaclub.com/data-privacy/
- group: company
  title: ''
  type: Blog
  url: https://nextbigideaclub.com/magazine/
- group: agent
  href: https://artifacts.apis.io/next-big-idea-club/well-known/next-big-idea-club-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/next-big-idea-club-well-known.yml
- group: auth
  href: https://artifacts.apis.io/next-big-idea-club/authentication/next-big-idea-club-authentication.yml
  title: ''
  type: Authentication
  url: authentication/next-big-idea-club-authentication.yml
- group: auth
  href: https://artifacts.apis.io/next-big-idea-club/scopes/next-big-idea-club-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/next-big-idea-club-scopes.yml
- group: agent
  href: https://artifacts.apis.io/next-big-idea-club/mcp/next-big-idea-club-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/next-big-idea-club-mcp.yml
- group: agent
  href: https://artifacts.apis.io/next-big-idea-club/llms/next-big-idea-club-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/next-big-idea-club-llms.txt
- group: design
  href: https://artifacts.apis.io/next-big-idea-club/conventions/next-big-idea-club-conventions.yml
  title: ''
  type: Conventions
  url: conventions/next-big-idea-club-conventions.yml
- group: design
  href: https://artifacts.apis.io/next-big-idea-club/errors/next-big-idea-club-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/next-big-idea-club-problem-types.yml
- group: auth
  href: https://artifacts.apis.io/next-big-idea-club/security/next-big-idea-club-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/next-big-idea-club-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/next-big-idea-club/terms/next-big-idea-club-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/next-big-idea-club-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/next-big-idea-club/eligibility/next-big-idea-club-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/next-big-idea-club-eligibility.yml
created: '2026-07-17'
description: Next Big Idea Club is a nonfiction book subscription club and podcast that curates the most important new nonfiction, chosen by a selection committee of Malcolm Gladwell, Adam Grant, Susan Cain, and Daniel Pink. Members receive curated new nonfiction, an in-app library, courses, and author interviews across the web and native iOS/Android apps. The consumer experience is powered by a first-party WordPress REST API (the members/v1 namespace) secured with OAuth 2.0 / OpenID Connect via the WP OAuth Server, with Stripe integration for subscription billing. This profile was seeded as a Bloomberg Beta portfolio lead and enriched from the provider's public /wp-json/ discovery and /.well-known/ OAuth surface.
image: https://nextbigideaclub.com/wp-content/plugins/helium/themes/helium/favicon.ico
layout: provider
modified: '2026-07-20'
name: Next Big Idea Club
nav: Providers
network: true
overview: 'Next Big Idea Club publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Books, Media, Subscription, and Nonfiction.


  Next Big Idea Club''s developer surface includes support, engineering blog, authentication, and 14 more developer resources.'
random_paper: 33
scopes:
- name: Next Big Idea Club Scopes
  scope_count: 4
  slug: next-big-idea-club-scopes
  summary_line: 4 scopes · authorizationCode
score:
  band: emerging
  composite: 19.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.9
      facet: regulatory
      mean: 18.4
      score: 24.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 18.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.0
  coverage:
    artifact_dirs: 18
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 64.3
    operational_transparency: 0.0
  previous_composite: 19.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 24.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/next-big-idea-club/next-big-idea-club-2026-08-07T185200.png
security:
- kind: authentication
  name: Next Big Idea Club Authentication
  slug: next-big-idea-club-authentication
  summary_line: oauth2/openIdConnect · 2 schemes
- kind: domain-security
  name: Next Big Idea Club Domain Security
  slug: next-big-idea-club-domain-security
  summary_line: TLSv1.3 · DMARC
slug: next-big-idea-club
tags:
- Company
- Books
- Media
- Subscription
- Nonfiction
- Education
- Membership
website: https://nextbigideaclub.com/
---
