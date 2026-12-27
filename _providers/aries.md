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
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/aries/hosts/aries-hosts.yml
  title: ''
  type: Hosts
  url: hosts/aries-hosts.yml
- group: company
  title: ''
  type: Website
  url: https://www.aries.global/
- group: auth
  href: https://artifacts.apis.io/aries/security/aries-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aries-domain-security.yml
- group: company
  title: ''
  type: About
  url: https://www.aries.global/about
- group: company
  title: ''
  type: Newsroom
  url: https://www.aries.global/newsroom
- group: company
  title: ''
  type: Careers
  url: https://www.aries.global/careers
- group: start
  title: ''
  type: Login
  url: https://app.aries.global/
- group: start
  title: ''
  type: SignUp
  url: https://app.aries.global/users/sign_up
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://app.aries.global/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://app.aries.global/terms-and-conditions
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/aries-global
coverage:
  checked: '2026-12-09'
  detail: Aries is an acquirer and operator of software companies whose site (www.aries.global) carries no API, developer docs or llms.txt, and whose only product host, app.aries.global, is the sign-in for its internal Aries One go-to-market app with no published contract.
  evidence:
  - status: 200
    url: https://www.aries.global/
  - status: 200
    url: https://www.aries.global/technology
  - status: 404
    url: https://www.aries.global/llms.txt
  - status: 200
    url: https://app.aries.global/
  reason: no-developer-program
  state: none
created: '2026-12-09'
description: Aries (Aries Global Software Limited) is an AI transformation platform that acquires and operates founder-led, mission-critical technology companies and transforms them to become AI-native, backed by General Catalyst. Its AI operating system, AriesOne, connects group data and context and orchestrates embedded agents across sales, product, support and operations; the Aries One app is a go-to-market and customer lifecycle management system. Aries publishes no public API, developer documentation or machine-readable contract.
image: https://framerusercontent.com/assets/E4fMTl5dT2rqawswnbCgfxdLdY.jpg
layout: provider
modified: '2026-12-09'
name: Aries
nav: Providers
network: true
overview: 'Aries is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Holding Company, Acquisition, and Enterprise Software.


  Aries'' developer surface includes signup flow and 10 more developer resources.'
random_paper: 12
score:
  band: minimal
  composite: 9.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 10.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.77
  coverage:
    artifact_dirs: 7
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
    developer_ergonomics: 0.0
    discoverability: 50.0
    operational_transparency: 0.0
  previous_composite: 9.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Aries Domain Security
  slug: aries-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: aries
tags:
- Company
- Artificial Intelligence
- Holding Company
- Acquisition
- Enterprise Software
- Go-To-Market
website: https://www.aries.global/
---
