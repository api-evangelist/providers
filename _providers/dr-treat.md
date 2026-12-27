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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: other
  href: https://artifacts.apis.io/dr-treat/hosts/dr-treat-hosts.yml
  title: ''
  type: Hosts
  url: hosts/dr-treat-hosts.yml
- group: docs
  title: ''
  type: Documentation
  url: https://help.drtreat.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/DrTreat
- group: auth
  href: https://artifacts.apis.io/dr-treat/security/dr-treat-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/dr-treat-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.drtreat.co/
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.drtreat.com/en
- group: commercial
  title: ''
  type: Pricing
  url: https://www.drtreat.co/membership/transparent-pricing/index
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.drtreat.co/privacy-policy
- group: other
  title: ''
  type: Leadership
  url: https://www.drtreat.co/about-us/team/index
- group: operate
  title: ''
  type: Contact
  url: https://www.drtreat.co/contact/index
coverage:
  checked: '2026-12-15'
  detail: Dr. Treat runs vet clinics and a consumer booking app (app.drtreat.com); its sitemap at www.drtreat.co lists no API, developer or integration page, contract discovery on api.drtreat.com, api.drtreat.co, www.drtreat.com and app.drtreat.com found no OpenAPI, GraphQL, AsyncAPI or MCP surface, and its GitHub org (DrTreat) lists no public repos.
  evidence:
  - status: 200
    url: https://www.drtreat.co/
  - status: 200
    url: https://www.drtreat.co/sitemap.xml
  - status: 200
    url: https://app.drtreat.com/
  - status: 200
    url: https://help.drtreat.com/en
  reason: no-developer-program
  state: none
created: '2026-12-15'
description: Dr. Treat (Dr. Treat, LLC) is a Y Combinator-backed veterinary practice with modern clinics in San Francisco and Burlingame, California, offering wellness and prevention, testing and diagnostics, advanced care, surgical procedures and urgent care for pets. Owners can join the Dr. Treat One membership or pay per visit, book appointments online, order food and medications, and manage care through the Dr. Treat iOS and Android apps. No public developer API is published.
image: https://www.drtreat.co/_files/images/homepage.jpg
layout: provider
modified: '2026-12-15'
name: Dr. Treat
nav: Providers
network: true
overview: 'Dr. Treat is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Veterinary, Pet Care, Healthcare, and Membership.


  Dr. Treat''s developer surface includes documentation, pricing, and 8 more developer resources.'
plans:
- name: Dr. Treat Plans Pricing
  plan_count: 0
  slug: dr-treat-plans-pricing
random_paper: 3
rate_limits:
- limit_count: 0
  name: Dr. Treat Rate Limits
  slug: dr-treat-rate-limits
score:
  band: minimal
  composite: 10.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.2
      facet: regulatory
      mean: 12.1
      score: 4.1
      weight: 0.15
    base: 11.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.62
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.1
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 50.0
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.5
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 4.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Dr. Treat Domain Security
  slug: dr-treat-domain-security
  summary_line: TLSv1.3 · DMARC
slug: dr-treat
tags:
- Company
- Veterinary
- Pet Care
- Healthcare
- Membership
- Mobile App
- San Francisco
website: https://www.drtreat.co/
---
