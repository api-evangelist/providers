---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  - sandbox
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
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 5.6
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Angi's Lead Integration API is an event-based, outbound push in which Angi POSTs each new homeowner lead as JSON to a partner-defined production (and optional testing) endpoint in real time. The partn
  name: Angi Lead Integration API
  slug: angi-lead-integration-api
artifact_total: 6
common:
- group: design
  href: https://artifacts.apis.io/angieslist-com/conventions/angieslist-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/angieslist-com-conventions.yml
- group: start
  href: https://artifacts.apis.io/angieslist-com/sandbox/angieslist-com-sandbox.yml
  title: ''
  type: Sandbox
  url: sandbox/angieslist-com-sandbox.yml
- group: auth
  href: https://artifacts.apis.io/angieslist-com/security/angieslist-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/angieslist-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/angieslist-com/authentication/angieslist-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/angieslist-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/angieslist-com/well-known/angieslist-com-intercom-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/angieslist-com-intercom-security.txt
- group: agent
  href: https://artifacts.apis.io/angieslist-com/well-known/angieslist-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/angieslist-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/angieslist-com/hosts/angieslist-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/angieslist-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/angieslist-com/integrations/angieslist-com-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/angieslist-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/angieslist-com/vendors/angieslist-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/angieslist-com-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/angieslist
- group: auth
  href: https://artifacts.apis.io/angieslist-com/security/angieslist-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/angieslist-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/angieslist-com/security/angieslist-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/angieslist-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: http://www.angieslist.com
- group: company
  title: ''
  type: About
  url: https://www.angi.com/aboutus.htm
- group: company
  title: ''
  type: Blog
  url: https://www.angi.com/articles
- group: operate
  title: ''
  type: Support
  url: https://www.angi.com/contact-us
- group: company
  title: ''
  type: InvestorRelations
  url: https://ir.angi.com/
- group: start
  title: ''
  type: SignUp
  url: https://signup.angi.com/pro
- group: commercial
  title: ''
  type: TermsOfService
  url: https://legal.angi.com/#contract-skmav5s0l
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://legal.angi.com/#privacy-policy
- group: other
  title: ''
  type: X
  url: https://x.com/angi_home
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/channel/UCzcJolZXhDi6VU77VI2cNDg
created: '2026-12-09'
description: 'Angie’s List, founded in 1995 as a consumer review service for local home-service contractors, now operates as Angi (Angi Inc., NASDAQ: ANGI) — its site is titled “Angi (formerly Angie’s List)” and angieslist.com redirects to angi.com. Angi is a home-services marketplace that connects homeowners with service professionals for repairs, remodeling, cleaning, landscaping and other projects, and lets pros join to receive leads. No public developer API or documentation was found on its sites.'
image: https://www.angi.com/favicon.ico
layout: provider
modified: '2026-12-09'
name: Angie’s List
nav: Providers
network: true
overview: 'Angie’s List is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Home Services, Marketplace, Contractors, and Reviews.


  Angie’s List''s developer surface includes sandbox, authentication, engineering blog, support, signup flow, YouTube channel, and 16 more developer resources.'
plans:
- name: Angie’s List Plans Pricing
  plan_count: 0
  slug: angieslist-com-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 0
  name: Angie’s List Rate Limits
  slug: angieslist-com-rate-limits
score:
  band: emerging
  composite: 25.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.77
      facet: regulatory
      mean: 15.1
      score: 26.9
      weight: 0.15
    base: 23.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.26
  coverage:
    artifact_dirs: 13
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 46.5
    discoverability: 67.9
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Angie’s List Authentication
  slug: angieslist-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Angie’s List Domain Security
  slug: angieslist-com-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Angie’s List Vulnerability Disclosure
  slug: angieslist-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: angieslist-com
tags:
- Company
- Home Services
- Marketplace
- Contractors
- Reviews
- Consumer
website: http://www.angieslist.com
---
