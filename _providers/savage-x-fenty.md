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
  href: https://artifacts.apis.io/savage-x-fenty/security/savage-x-fenty-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/savage-x-fenty-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.savagex.com/
- group: operate
  title: ''
  type: Support
  url: https://help.savagex.com/hc/en-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.savagex.com/termsandconditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.savagex.com/privacy
- group: commercial
  href: https://artifacts.apis.io/savage-x-fenty/terms/savage-x-fenty-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/savage-x-fenty-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/savage-x-fenty/privacy/savage-x-fenty-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/savage-x-fenty-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/savage-x-fenty/eligibility/savage-x-fenty-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/savage-x-fenty-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/savage-x-fenty/data-license/savage-x-fenty-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/savage-x-fenty-data-license.yml
coverage:
  checked: '2026-08-05'
  detail: 'Savage X Fenty ships only an end-user shopping site and mobile apps: its one first-party API host, the AWS API Gateway at gateway.savagex.com, answers {"message":"Forbidden"} to every path including /openapi.json and /.well-known/*, its docs.savagex.com GitHub Pages site 302s into TechStyle''s private GitHub Enterprise SSO (github.com/enterprises/techstyle-emu), developer.savagex.com does not resolve, and there is no public GitHub org — so there is no developer program to profile, only internal plumbing.'
  evidence:
  - status: 403
    url: https://gateway.savagex.com/openapi.json
  - status: 403
    url: https://gateway.savagex.com/.well-known/agent-card.json
  - status: 200
    url: https://docs.savagex.com/
  - status: 404
    url: https://www.savagex.com/robots.txt
  - status: 404
    url: https://www.savagex.com/.well-known/security.txt
  - status: 404
    url: https://www.savagex.com/.well-known/agent-card.json
  - status: 404
    url: https://www.savagex.com/.well-known/agent.json
  - status: 404
    url: https://api.github.com/orgs/savagex
  reason: no-developer-program
  state: none
created: '2026-08-05'
description: Savage X Fenty is a direct-to-consumer lingerie, intimates, sleepwear and loungewear brand co-founded by Rihanna in 2018 and operated as part of TechStyle Fashion Group. It sells through savagex.com and its own iOS and Android shopping apps on a membership model — Savage X Rewards — where members unlock member pricing and store credits, or "skip the month" between the 1st and 5th to avoid the charge. The commerce stack is a custom TechStyle backend fronted by Next.js and Builder.io, behind a Cloudflare edge, with an AWS API Gateway at gateway.savagex.com. Savage X Fenty publishes no public developer program, no API reference, and no machine-readable contract; its first-party API gateway and its engineering docs site are both closed to the public.
image: https://cdn.builder.io/api/v1/image/assets%2F380497d2350243c7a3f60aeae82dfc2d%2F20c959ce5dc147ddae2db44ec7c2bce2
layout: provider
modified: '2026-08-05'
name: Savage X Fenty
nav: Providers
network: true
overview: 'Savage X Fenty is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fashion, Apparel, Lingerie, and Retail.


  Savage X Fenty''s developer surface includes support and 8 more developer resources.'
random_paper: 31
score:
  band: minimal
  composite: 10.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 11.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.9
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 10.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/savage-x-fenty/savage-x-fenty-2026-09-02T154439.png
security:
- kind: domain-security
  name: Savage X Fenty Domain Security
  slug: savage-x-fenty-domain-security
  summary_line: TLSv1.3 · DMARC
slug: savage-x-fenty
tags:
- Company
- Fashion
- Apparel
- Lingerie
- Retail
- E-Commerce
- Direct to Consumer
- Subscription
website: https://www.savagex.com/
---
