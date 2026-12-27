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
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: RoxSkin Agentic Access
  operation_count: 5
  slug: roxskin-io-agentic-access
  summary_line: 5 operations
api_count: 1
apis:
- baseURL: https://roxskin.io
  baseurl_source: declared
  description: The Athletes API from RoxSkin — 2 operation(s) for athletes.
  name: RoxSkin Athletes API
  slug: roxskin-io-athletes-api
- baseURL: https://roxskin.io
  baseurl_source: declared
  description: The Platform API from RoxSkin — 1 operation(s) for platform.
  name: RoxSkin Platform API
  slug: roxskin-io-platform-api
- baseURL: https://roxskin.io
  baseurl_source: declared
  description: The Races API from RoxSkin — 2 operation(s) for races.
  name: RoxSkin Races API
  slug: roxskin-io-races-api
artifact_total: 7
common:
- group: agent
  href: https://artifacts.apis.io/roxskin-io/agentic-access/roxskin-io-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/roxskin-io-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/roxskin-io/plans/roxskin-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/roxskin-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/roxskin-io/rules/roxskin-io-rules.yml
  title: ''
  type: Spectral
  url: rules/roxskin-io-rules.yml
- group: design
  href: https://artifacts.apis.io/roxskin-io/conformance/roxskin-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/roxskin-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/roxskin-io/llms/roxskin-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/roxskin-io-llms.txt
- group: other
  href: https://artifacts.apis.io/roxskin-io/hosts/roxskin-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/roxskin-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/roxskin-io/vendors/roxskin-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/roxskin-io-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://roxskin.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://roxskin.io/privacy
- group: start
  title: ''
  type: Login
  url: https://roxskin.io/login
- group: docs
  title: ''
  type: APIReference
  url: https://roxskin.io/guides
- group: auth
  href: https://artifacts.apis.io/roxskin-io/security/roxskin-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/roxskin-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://roxskin.io/
created: '2026-11-24'
description: RoxSkin is an independent platform that enables HYROX athletes to obtain sponsorships by creating a 3D avatar of themselves. Athletes can list their race participation, receive brand bids for logo spots on their avatar, and earn commissions when the logos are displayed during the race. The service provides tools such as race calendars, training plans, and various calculators to support athletes throughout their HYROX journey.
image: https://roxskin.io/opengraph-image?33ad4710b3fb230b
layout: provider
modified: '2026-11-24'
name: RoxSkin
nav: Providers
network: true
overview: 'RoxSkin publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs: Athletes API, Platform API, and Races API. Tagged areas include Fitness, Sponsorship, HYROX, 3D Avatar, and Community.


  The RoxSkin catalog on APIs.io includes 1 Spectral governance ruleset.


  RoxSkin''s developer surface includes API reference and 12 more developer resources.'
plans:
- name: RoxSkin Plans Pricing
  plan_count: 15
  slug: roxskin-io-plans-pricing
random_paper: 3
rules:
- authorship: generated
  effective_rule_count: 73
  extends:
  - spectral:oas
  name: RoxSkin API Rules
  rule_count: 32
  severity_counts:
    error: 30
    hint: 0
    info: 1
    warn: 1
  slug: roxskin-io-rules
score:
  band: thin
  composite: 32.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    base: 32.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.42
  coverage:
    artifact_dirs: 14
    catalog_earned: 53.5
    catalog_earned_first_party: 12.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 18.2
    contract_quality: 44.0
    developer_ergonomics: 7.0
    discoverability: 73.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 32.4
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 3
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: domain-security
  name: RoxSkin Domain Security
  slug: roxskin-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: roxskin-io
tags:
- Fitness
- Sponsorship
- HYROX
- 3D Avatar
- Community
website: https://roxskin.io/
---
