---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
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
    dynamic_client_registration: true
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
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: operate
  href: https://artifacts.apis.io/totalexpert/changelog/totalexpert-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/totalexpert-changelog.yml
- group: agent
  href: https://artifacts.apis.io/totalexpert/well-known/totalexpert-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/totalexpert-well-known.yml
- group: other
  href: https://artifacts.apis.io/totalexpert/hosts/totalexpert-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/totalexpert-hosts.yml
- group: other
  href: https://artifacts.apis.io/totalexpert/vendors/totalexpert-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/totalexpert-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.totalexpert.com/terms-of-service
- group: operate
  title: ''
  type: StatusPage
  url: https://status.totalexpert.com/
- group: auth
  title: ''
  type: Security
  url: https://www.totalexpert.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.totalexpert.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.totalexpert.com/resources/news
- group: other
  title: ''
  type: Leadership
  url: https://www.totalexpert.com/leadership
- group: company
  title: ''
  type: Blog
  url: https://www.totalexpert.com/resources/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://totalexpert-trainingteam.s3.us-east-2.amazonaws.com/TE_DeveloperGuideResources/Getting+Started+with+the+Total+Expert+API.pdf
- group: docs
  title: ''
  type: Documentation
  url: https://help.totalexpert.com/
- group: auth
  href: https://artifacts.apis.io/totalexpert/security/totalexpert-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/totalexpert-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.totalexpert.com
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: null
    url: https://help.totalexpert.com/mcp
  - status: 403
    url: https://status.totalexpert.com/mcp
  - status: 200
    url: https://www.totalexpert.com
  reason: no-developer-program
  state: none
created: '2026-12-25'
description: TotalExpert provides a Customer Operating System for financial services, enabling banks, credit unions, and mortgage lenders to engage customers through personalized communications, AI‑driven sales assistance, and integrated marketing tools. The platform unifies data, automation, and analytics to improve acquisition, retention, and compliance across the financial sector.
image: https://cdn.prod.website-files.com/6829b31a722bcd8064fdee21/6890d1986ea560ac8dd4e05f_OGNew.png
layout: provider
modified: '2026-12-25'
name: TotalExpert
nav: Providers
network: true
overview: 'TotalExpert is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Financial Services, Marketing Automation, Artificial Intelligence, and Customer Engagement.


  TotalExpert''s developer surface includes changelog, engineering blog, getting-started guide, documentation, and 11 more developer resources.'
random_paper: 12
score:
  band: emerging
  composite: 19.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.94
      facet: regulatory
      mean: 15.1
      score: 21.4
      weight: 0.15
    base: 18.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.14
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 51.8
    operational_transparency: 38.1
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
    score: 21.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: TotalExpert Domain Security
  slug: totalexpert-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: totalexpert
tags:
- Company
- Financial Services
- Marketing Automation
- Artificial Intelligence
- Customer Engagement
website: https://www.totalexpert.com
---
