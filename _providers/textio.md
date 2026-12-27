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
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/textio/security/textio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/textio-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://textio.com/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://textio.com/blog/rss.xml
- group: company
  title: ''
  type: Website
  url: https://textio.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.textio.com/
- group: design
  href: https://artifacts.apis.io/textio/lifecycle/textio-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/textio-lifecycle.yml
created: '2026-07-17'
description: Textio is an augmented-writing platform that uses AI to help managers and HR teams write clearer, more actionable, and less biased performance feedback, recruiting outreach, and job posts. Used by 100,000+ managers at companies including T-Mobile, NASDAQ, Strava, and Upwork, Textio analyzes tone and language as people write and flags biased, low-impact, or unclear phrasing in real time. It is delivered as a web application with browser and editor integrations. Probing textio.com found no public developer API, OpenAPI specification, SDKs, developer portal, or .well-known discovery documents (the site is a HubSpot-hosted single-page app that serves a soft-404 shell for all such paths); api.textio.com exposes only an application health check. Textio does operate a public system status page.
image: https://textio.com/_/cache/images/brandassets/textio-logo-scribble-1200x630.png
layout: provider
modified: '2026-10-06'
name: Textio
nav: Providers
network: true
overview: 'Textio is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Augmented Writing, Human Resources, Recruiting, and Inclusive Language.


  Textio''s developer surface includes engineering blog and 5 more developer resources.'
random_paper: 29
score:
  band: minimal
  composite: 4.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.32
      facet: regulatory
      mean: 18.8
      score: 3.3
      weight: 0.15
    base: 7.14
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.81
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 14.3
  previous_composite: 4.8
  provenance: null
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/textio/textio-2026-09-02T163257.png
security:
- kind: domain-security
  name: Textio Domain Security
  slug: textio-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: textio
tags:
- Company
- Augmented Writing
- Human Resources
- Recruiting
- Inclusive Language
- Feedback
- AI Writing
- Talent
website: https://textio.com/
---
