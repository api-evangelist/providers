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
api_count: 1
apis:
- description: Connect Your Systems
  name: Mimeo APIs
  slug: mimeo-apis
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/mimeo/well-known/mimeo-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mimeo-well-known.yml
- group: other
  href: https://artifacts.apis.io/mimeo/hosts/mimeo-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mimeo-hosts.yml
- group: other
  href: https://artifacts.apis.io/mimeo/vendors/mimeo-vendors.yml
  title: ''
  type: Vendors
  url: vendors/mimeo-vendors.yml
- group: build
  href: https://artifacts.apis.io/mimeo/packages/mimeo-packages.yml
  title: ''
  type: SDKs
  url: packages/mimeo-packages.yml
- group: build
  href: https://artifacts.apis.io/mimeo/packages/mimeo-packages.yml
  title: ''
  type: Packages
  url: packages/mimeo-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.mimeo.com/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.mimeo.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://www.mimeo.com/news/
- group: start
  title: ''
  type: Login
  url: https://digital.mimeo.com/login
- group: other
  title: ''
  type: Leadership
  url: https://www.mimeo.com/team/
- group: docs
  title: ''
  type: Documentation
  url: https://www.mimeo.com/resources/print/guides/
- group: company
  title: ''
  type: Blog
  url: https://www.mimeo.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Mimeo
- group: auth
  href: https://artifacts.apis.io/mimeo/security/mimeo-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/mimeo-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/mimeo/security/mimeo-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mimeo-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.mimeo.com
coverage:
  checked: '2026-12-16'
  detail: Mimeo provides printing services and does not expose a software API.
  evidence:
  - status: 200
    url: https://www.mimeo.com/services/mimeo-apis/
  reason: not-a-software-company
  state: none
created: '2026-12-16'
description: Mimeo provides on-demand printing, custom packaging, warehousing, fulfillment, and digital content distribution services. Their platform enables businesses to create, print, and deliver a wide range of marketing and operational materials, integrating with various systems and offering secure content handling through Mimeo Digital and Mimeo Marketplace. The company serves multiple industries including healthcare, education, finance, and manufacturing, delivering scalable print solutions worldwide.
layout: provider
modified: '2026-12-16'
name: Mimeo
nav: Providers
network: true
overview: 'Mimeo is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Printing, On-Demand, Fulfillment, and Digital.


  Mimeo''s developer surface includes documentation, engineering blog, and 14 more developer resources.'
random_paper: 15
score:
  band: emerging
  composite: 17.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.01
      facet: regulatory
      mean: 15.1
      score: 21.8
      weight: 0.15
    base: 15.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.97
  coverage:
    artifact_dirs: 7
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 18.6
    discoverability: 48.2
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 17.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Mimeo Domain Security
  slug: mimeo-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Mimeo Trust Center
  slug: mimeo-trust-center
  summary_line: trust center published
slug: mimeo
tags:
- Printing
- On-Demand
- Fulfillment
- Digital
website: https://www.mimeo.com
---
