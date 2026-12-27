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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/attain/hosts/attain-hosts.yml
  title: ''
  type: Hosts
  url: hosts/attain-hosts.yml
- group: other
  href: https://artifacts.apis.io/attain/vendors/attain-vendors.yml
  title: ''
  type: Vendors
  url: vendors/attain-vendors.yml
- group: company
  title: ''
  type: Blog
  url: https://joinattain.com/blog
- group: auth
  href: https://artifacts.apis.io/attain/security/attain-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/attain-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://joinattain.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://joinattain.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://joinattain.com/terms
- group: start
  title: ''
  type: Login
  url: https://app.joinattain.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/attain-technologies
coverage:
  checked: '2026-12-09'
  detail: Attain Technologies runs a closed distributor-ordering app (app.joinattain.com, a login) and its Framer marketing site links no developer docs, API reference or pricing, while the only API-shaped path, app.joinattain.com/api/mcp, is undocumented and answers 401.
  evidence:
  - status: 200
    url: https://joinattain.com/
  - status: 404
    url: https://joinattain.com/api
  - status: 404
    url: https://joinattain.com/integrations
  - status: 401
    url: https://app.joinattain.com/api/mcp
  reason: no-developer-program
  state: none
created: '2026-12-09'
description: 'Attain (Attain Technologies, Inc., a Y Combinator W22 company) runs a B2B wholesale ordering platform for food and convenience-store distribution: distributors give their sales reps and convenience-store customers a personalized app to place orders from, replacing paper invoices and phone orders, and manage their operations in one place. Attain publishes no public developer program, API documentation or machine-readable contract; its web app at app.joinattain.com is a distributor login.'
image: https://framerusercontent.com/assets/vib3tsg6qBNZHbX6pTW0leRpQGk.png
layout: provider
modified: '2026-12-09'
name: Attain
nav: Providers
network: true
overview: 'Attain is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Wholesale, Distribution, Convenience Stores, and Food Service.


  Attain''s developer surface includes engineering blog and 8 more developer resources.'
plans:
- name: Attain Plans Pricing
  plan_count: 0
  slug: attain-plans-pricing
random_paper: 1
score:
  band: minimal
  composite: 10.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 11.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.62
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 4.8
  previous_composite: 10.6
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
security:
- kind: domain-security
  name: Attain Domain Security
  slug: attain-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: attain
tags:
- Company
- Wholesale
- Distribution
- Convenience Stores
- Food Service
- Ordering
- B2B
- Supply Chain
website: https://joinattain.com/
---
