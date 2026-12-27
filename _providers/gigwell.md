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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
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
- description: REST API for the Gigwell booking platform, covering organization and roster members, bookings, deal creation, reports and custom filtered exports, and deleted-item feeds. Requests are authenticated wi
  name: Gigwell Public API
  slug: gigwell-public-api
artifact_total: 5
common:
- group: operate
  href: https://artifacts.apis.io/gigwell/rate-limits/gigwell-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/gigwell-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/gigwell/plans/gigwell-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/gigwell-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/gigwell/components/gigwell-components.yml
  title: ''
  type: Components
  url: components/gigwell-components.yml
- group: operate
  href: https://artifacts.apis.io/gigwell/changelog/gigwell-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/gigwell-changelog.yml
- group: design
  href: https://artifacts.apis.io/gigwell/conventions/gigwell-conventions.yml
  title: ''
  type: Conventions
  url: conventions/gigwell-conventions.yml
- group: auth
  href: https://artifacts.apis.io/gigwell/authentication/gigwell-authentication.yml
  title: ''
  type: Authentication
  url: authentication/gigwell-authentication.yml
- group: operate
  href: https://artifacts.apis.io/gigwell/lifecycle/gigwell-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/gigwell-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/gigwell/lifecycle/gigwell-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/gigwell-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/gigwell/errors/gigwell-error-codes.yml
  title: ''
  type: ErrorCatalog
  url: errors/gigwell-error-codes.yml
- group: design
  href: https://artifacts.apis.io/gigwell/conformance/gigwell-conformance.yml
  title: ''
  type: Conformance
  url: conformance/gigwell-conformance.yml
- group: agent
  href: https://artifacts.apis.io/gigwell/llms/gigwell-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gigwell-llms.txt
- group: auth
  href: https://artifacts.apis.io/gigwell/well-known/gigwell-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/gigwell-help-security.txt
- group: agent
  href: https://artifacts.apis.io/gigwell/well-known/gigwell-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/gigwell-well-known.yml
- group: other
  href: https://artifacts.apis.io/gigwell/hosts/gigwell-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gigwell-hosts.yml
- group: build
  href: https://artifacts.apis.io/gigwell/integrations/gigwell-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/gigwell-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/gigwell/vendors/gigwell-vendors.yml
  title: ''
  type: Vendors
  url: vendors/gigwell-vendors.yml
- group: start
  title: ''
  type: GettingStarted
  url: http://help.gigwell.com/en/articles/78306-account-integration-setup
- group: auth
  href: https://artifacts.apis.io/gigwell/security/gigwell-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gigwell-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.gigwell.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.gigwell.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.gigwell.com/docs/category/gigwell-api
- group: operate
  title: ''
  type: Support
  url: https://help.gigwell.com/en/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.gigwell.com/
- group: operate
  title: ''
  type: ChangeLog
  url: https://updates.gigwell.com/en/changelog
- group: company
  title: ''
  type: Blog
  url: https://www.gigwell.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.gigwell.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://www.gigwell.com/signup
- group: start
  title: ''
  type: Login
  url: https://www.gigwell.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://privacy.gigwell.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://privacy.gigwell.com/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://www.gigwell.com/press
- group: other
  title: ''
  type: Leadership
  url: https://www.gigwell.com/team
- group: company
  title: ''
  type: Careers
  url: https://www.gigwell.com/jobs
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/gigwell
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/gigwell
created: '2026-12-16'
description: Gigwell (Gigwell, Inc.) is an end-to-end booking management platform for live entertainment, used by artists, booking agencies, speakers and talent buyers to streamline bookings, manage deals and rosters, automate ticket counts (Ticket Counts Pro) and find more gigs (Tour IQ). Backed by Y Combinator, with offices listed in San Francisco and Barcelona. Gigwell publishes a public REST API, authenticated with long-lived Personal Access Tokens (Bearer), that exposes organization members, agency rosters, bookings, deals, reports and deleted-item feeds.
image: https://statics.gigwell.com/opengraph_full_logo.jpg
layout: provider
modified: '2026-12-16'
name: Gigwell
nav: Providers
network: true
overview: 'Gigwell is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Booking Management, Live Entertainment, Music Industry, and Talent Agencies.


  Gigwell''s developer surface includes changelog, authentication, getting-started guide, documentation, API reference, support, engineering blog, and 28 more developer resources.'
plans:
- name: Gigwell Plans Pricing
  plan_count: 8
  slug: gigwell-plans-pricing
random_paper: 27
rate_limits:
- limit_count: 1
  name: Gigwell Rate Limits
  slug: gigwell-rate-limits
score:
  band: developing
  composite: 43.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.83
      facet: regulatory
      mean: 15.1
      score: 27.3
      weight: 0.15
    base: 41.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 43.37
  coverage:
    artifact_dirs: 19
    catalog_earned: 57.0
    catalog_earned_first_party: 20.0
    catalog_gap: 58.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 12.2
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 46.5
    discoverability: 87.5
    operational_transparency: 69.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 31.2
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 27.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Gigwell Authentication
  slug: gigwell-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Gigwell Domain Security
  slug: gigwell-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: gigwell
tags:
- Company
- Booking Management
- Live Entertainment
- Music Industry
- Talent Agencies
- Event
- Ticketing
website: https://www.gigwell.com
---
