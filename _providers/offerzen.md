---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - plans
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/offerzen/plans/offerzen-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/offerzen-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/offerzen/changelog/offerzen-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/offerzen-changelog.yml
- group: agent
  href: https://artifacts.apis.io/offerzen/llms/offerzen-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/offerzen-llms.txt
- group: auth
  href: https://artifacts.apis.io/offerzen/well-known/offerzen-docs-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/offerzen-docs-security.txt
- group: agent
  href: https://artifacts.apis.io/offerzen/well-known/offerzen-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/offerzen-well-known.yml
- group: other
  href: https://artifacts.apis.io/offerzen/hosts/offerzen-hosts.yml
  title: ''
  type: Hosts
  url: hosts/offerzen-hosts.yml
- group: other
  href: https://artifacts.apis.io/offerzen/vendors/offerzen-vendors.yml
  title: ''
  type: Vendors
  url: vendors/offerzen-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.offerzen.com/terms
- group: start
  title: ''
  type: SignUp
  url: https://www.offerzen.com/candidate/signup
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.offerzen.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.offerzen.com/hire-developers/pricing
- group: other
  title: ''
  type: Leadership
  url: https://www.offerzen.com/team
- group: company
  title: ''
  type: Blog
  url: https://www.offerzen.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.offerzen.com/en/articles/14133729-how-to-prep-for-screening-or-first-call-interviews
- group: docs
  title: ''
  type: Documentation
  url: https://docs.offerzen.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/offerzen
- group: auth
  href: https://artifacts.apis.io/offerzen/security/offerzen-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/offerzen-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.offerzen.com
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://palantir.offerzen.com/api/graphql
  - status: 401
    url: https://palantir.offerzen.com/api/mcp
  - status: 200
    url: https://www.offerzen.com
  reason: partner-login
  state: gated
created: '2026-12-17'
description: OfferZen is a South African tech talent recruitment platform that connects software developers with companies. It offers hiring services, a marketplace for developers, recruiter tools, contracting options, pricing plans, and resources such as salary calculators, hiring playbooks, and community events. The platform provides product guides, FAQs, and reports on the software developer market in South Africa.
image: https://s3.eu-west-1.amazonaws.com/images.offerzen.com/Webflow-cms/Candidate/OfferZen_homepage_meta_image.png
layout: provider
modified: '2026-12-17'
name: Offerzen
nav: Providers
network: true
overview: 'Offerzen is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Tech Talent Recruitment, Marketplace, Embedded Recruiter, Contracting, and Salary Insights.


  Offerzen''s developer surface includes changelog, signup flow, pricing, engineering blog, getting-started guide, documentation, and 12 more developer resources.'
plans:
- name: Offerzen Plans Pricing
  plan_count: 3
  slug: offerzen-plans-pricing
random_paper: 23
score:
  band: thin
  composite: 28.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.14
      facet: regulatory
      mean: 15.1
      score: 22.7
      weight: 0.15
    base: 27.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.65
  coverage:
    artifact_dirs: 10
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 67.9
    operational_transparency: 28.6
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - south-africa
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 28.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Offerzen Domain Security
  slug: offerzen-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: offerzen
tags:
- Tech Talent Recruitment
- Marketplace
- Embedded Recruiter
- Contracting
- Salary Insights
- Community
website: https://www.offerzen.com
---
