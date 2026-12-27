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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 22.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API documented on the Squadcard website, but no machine‑readable contract was found.
  name: Squadcard API
  slug: squadcard-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/squadcard-app/plans/squadcard-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/squadcard-app-plans-pricing.yml
- group: auth
  title: ''
  type: Security
  url: https://squadcard.app/support
- group: agent
  href: https://artifacts.apis.io/squadcard-app/llms/squadcard-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/squadcard-app-llms.txt
- group: auth
  href: https://artifacts.apis.io/squadcard-app/well-known/squadcard-app-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/squadcard-app-security.txt
- group: agent
  href: https://artifacts.apis.io/squadcard-app/well-known/squadcard-app-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/squadcard-app-well-known.yml
- group: other
  href: https://artifacts.apis.io/squadcard-app/hosts/squadcard-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/squadcard-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/squadcard-app/vendors/squadcard-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/squadcard-app-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://squadcard.app/terms
- group: operate
  title: ''
  type: Support
  url: https://squadcard.app/help
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://squadcard.app/privacy
- group: start
  title: ''
  type: Login
  url: https://squadcard.app/signin
- group: docs
  title: ''
  type: Documentation
  url: https://squadcard.app/guides
- group: commercial
  title: ''
  type: Pricing
  url: https://squadcard.app/pricing
- group: auth
  href: https://artifacts.apis.io/squadcard-app/security/squadcard-app-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/squadcard-app-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/squadcard-app/security/squadcard-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/squadcard-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://squadcard.app/
coverage:
  checked: '2026-11-25'
  detail: Documentation pages exist but no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found.
  evidence:
  - status: 0
    url: https://api.squadcard.app/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-25'
description: Squadcard is a mobile app for football groups that play weekly, helping members see who is in, organize fair teams, and view ratings from teammates. It provides player cards, season awards, and tools to manage kickabouts, fostering community and competitive spirit among local soccer enthusiasts.
image: https://squadcard.app/images/squadcard.png
layout: provider
modified: '2026-11-25'
name: Squadcard
nav: Providers
network: true
overview: 'Squadcard is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Football, Mobile App, Sports, Community, and Team Management.


  Squadcard''s developer surface includes support, documentation, pricing, and 13 more developer resources.'
plans:
- name: Squadcard Plans Pricing
  plan_count: 13
  slug: squadcard-app-plans-pricing
random_paper: 38
score:
  band: emerging
  composite: 25.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.01
      facet: regulatory
      mean: 15.1
      score: 28.5
      weight: 0.15
    base: 23.88
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.89
  coverage:
    artifact_dirs: 11
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 75.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 25.9
  provenance:
    conformance: unknown
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Squadcard Domain Security
  slug: squadcard-app-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Squadcard Vulnerability Disclosure
  slug: squadcard-app-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: squadcard-app
tags:
- Football
- Mobile App
- Sports
- Community
- Team Management
website: https://squadcard.app/
---
