---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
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
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/onelocal/well-known/onelocal-intercom-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/onelocal-intercom-security.txt
- group: agent
  href: https://artifacts.apis.io/onelocal/well-known/onelocal-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/onelocal-well-known.yml
- group: commercial
  href: https://artifacts.apis.io/onelocal/plans/onelocal-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/onelocal-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/onelocal/hosts/onelocal-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/onelocal-hosts.yml
- group: build
  href: https://artifacts.apis.io/onelocal/integrations/onelocal-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/onelocal-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/onelocal/vendors/onelocal-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/onelocal-vendors.yml
- group: auth
  href: https://artifacts.apis.io/onelocal/security/onelocal-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/onelocal-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://onelocal.com/
- group: company
  title: ''
  type: Blog
  url: https://www.onelocal.com/resources/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.onelocal.com/plans
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.onelocal.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.onelocal.com/terms
- group: operate
  title: ''
  type: HelpCenter
  url: https://intercom.help/onelocal/en/
- group: start
  title: ''
  type: Login
  url: https://dashboard.onelocal.com/login
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/onelocal
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.onelocal.com/privacy
coverage:
  checked: '2026-12-23'
  detail: OneLocal documents no public API or developer portal; its help centre routes all integration through four first-party Zapier apps (LocalContacts, LocalReviews, LocalMessages, LocalReferrals) and Webhooks by Zapier, and the MCP paths on its app and dashboard hosts answer 401 with no documentation behind them.
  evidence:
  - status: 200
    url: https://www.onelocal.com/
  - status: 404
    url: https://www.onelocal.com/developers
  - status: 200
    url: https://intercom.help/onelocal/en/articles/3691407-connecting-onelocal-to-your-application-through-zapier-webhooks
  - status: 200
    url: https://zapier.com/apps/onelocal-localreviews/integrations
  - status: 401
    url: https://app.onelocal.com/api/mcp
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: OneLocal (Gata Labs Inc., Canada) is an AI-powered marketing platform for local service businesses such as plumbers, HVAC, dentists and med spas. Its AI assistant Pepper builds and maintains websites and SEO, Google Business Profile listings, blogs, review requests, a 24/7 receptionist and ads. OneLocal publishes no public developer API; its products (LocalContacts, LocalReviews, LocalMessages, LocalReferrals) connect to other software through first-party Zapier apps.
image: https://www.onelocal.com/img/og/home.jpg
layout: provider
modified: '2026-12-23'
name: OneLocal
nav: Providers
network: true
overview: 'OneLocal is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Marketing, Local Business, Reviews, and SMS.


  OneLocal''s developer surface includes engineering blog, pricing, and 14 more developer resources.'
plans:
- name: OneLocal Plans Pricing
  plan_count: 3
  slug: onelocal-plans-pricing
random_paper: 5
score:
  band: emerging
  composite: 20.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.78
      facet: regulatory
      mean: 20.4
      score: 15.2
      weight: 0.15
    base: 21.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.71
  coverage:
    artifact_dirs: 7
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 58.9
    operational_transparency: 14.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: OneLocal Domain Security
  slug: onelocal-domain-security
  summary_line: TLSv1.2 · HSTS · DMARC
slug: onelocal
tags:
- Company
- Marketing
- Local Business
- Reviews
- SMS
- Small Business
- Artificial Intelligence
website: https://onelocal.com/
---
