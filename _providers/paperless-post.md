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
    agentic_commerce: platform
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: platform
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 17.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'The Paperless Post Party Shop storefront is the only machine-callable surface on any paperlesspost.com host. It is Shopify-hosted and implements the Universal Commerce Protocol (UCP) for agent-driven '
  name: Paperless Post Party Shop Agent Commerce Surface
  slug: party-shop
artifact_total: 5
common:
- group: auth
  href: https://artifacts.apis.io/paperless-post/security/paperless-post-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/paperless-post-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.paperlesspost.com/
- group: company
  title: ''
  type: About
  url: https://www.paperlesspost.com/about
- group: commercial
  title: ''
  type: Pricing
  url: https://www.paperlesspost.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.paperlesspost.com/accounts/new
- group: start
  title: ''
  type: Login
  url: https://www.paperlesspost.com/session/new
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.paperlesspost.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.paperlesspost.com/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://paperlesspost.zendesk.com/hc/en-us
- group: company
  title: ''
  type: Blog
  url: https://www.paperlesspost.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/paperlesspost
- group: company
  title: ''
  type: Careers
  url: https://www.paperlesspost.com/about/careers
- group: operate
  title: ''
  type: StatusPage
  url: https://status.paperlesspost.com/
- group: design
  href: https://artifacts.apis.io/paperless-post/lifecycle/paperless-post-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/paperless-post-lifecycle.yml
- group: agent
  href: https://artifacts.apis.io/paperless-post/llms/paperless-post-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/paperless-post-llms.txt
- group: agent
  href: https://artifacts.apis.io/paperless-post/well-known/paperless-post-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/paperless-post-well-known.yml
- group: agent
  href: https://artifacts.apis.io/paperless-post/mcp/paperless-post-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/paperless-post-mcp.yml
- group: auth
  href: https://artifacts.apis.io/paperless-post/authentication/paperless-post-authentication.yml
  title: ''
  type: Authentication
  url: authentication/paperless-post-authentication.yml
- group: auth
  href: https://artifacts.apis.io/paperless-post/scopes/paperless-post-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/paperless-post-scopes.yml
- group: design
  href: https://artifacts.apis.io/paperless-post/conformance/paperless-post-conformance.yml
  title: ''
  type: Conformance
  url: conformance/paperless-post-conformance.yml
- group: design
  href: https://artifacts.apis.io/paperless-post/conventions/paperless-post-conventions.yml
  title: ''
  type: Conventions
  url: conventions/paperless-post-conventions.yml
- group: other
  title: ''
  type: SecondaryMarket
  url: https://forgeglobal.com/paperless-post_stock/
- group: commercial
  href: https://artifacts.apis.io/paperless-post/terms/paperless-post-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/paperless-post-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/paperless-post/privacy/paperless-post-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/paperless-post-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/paperless-post/eligibility/paperless-post-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/paperless-post-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/paperless-post/ai-preferences/paperless-post-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/paperless-post-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/paperless-post/data-license/paperless-post-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/paperless-post-data-license.yml
created: '2026-08-04'
description: Paperless Post is a New York City based digital and print stationery company whose platform lets people design, send, and manage online invitations, greeting cards, save-the-dates, and free Flyers for weddings, birthdays, holidays, business events, and other occasions. Founded in 2008 by siblings James and Alexa Hirschfeld, it pairs an in-house design studio with licensed designer collections (Oscar de la Renta, Rifle Paper Co., Marimekko and others) and adds RSVP tracking, guest messaging, event websites, mobile apps, and a Party Shop. Paperless Post publishes no public developer program, API reference, or machine-readable specification; the /api/v1 endpoints named in its robots.txt serve its own first-party web and mobile clients only.
image: https://avatars.githubusercontent.com/u/282691?v=4
layout: provider
mcp_servers:
- description: Remote MCP server at partyshop.paperlesspost.com over HTTP; 5 tools listed.
  name: Paperless Post MCP Server
  slug: paperless-post-party-shop
modified: '2026-08-04'
name: Paperless Post
nav: Providers
network: true
overview: 'Paperless Post is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Invitations, Event, Greeting Cards, and Stationery.


  Paperless Post''s developer surface includes pricing, signup flow, support, engineering blog, authentication, and 22 more developer resources.'
random_paper: 34
scopes:
- name: Paperless Post Scopes
  scope_count: 4
  slug: paperless-post-scopes
  summary_line: 4 scopes · authorizationCode
score:
  band: thin
  composite: 32.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.26
      facet: regulatory
      mean: 15.1
      score: 30.2
      weight: 0.15
    base: 30.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.47
  coverage:
    artifact_dirs: 18
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 85.0
    operational_transparency: 28.6
  previous_composite: 32.5
  provenance:
    conformance: first-party
    mcp: platform-generated
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 30.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Paperless Post Authentication
  slug: paperless-post-authentication
  summary_line: oauth2/openIdConnect · 2 schemes
- kind: domain-security
  name: Paperless Post Domain Security
  slug: paperless-post-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: paperless-post
tags:
- Company
- Invitations
- Event
- Greeting Cards
- Stationery
- Consumer
- E-Commerce
- RSVP
- Design
website: https://www.paperlesspost.com/
---
