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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/neume-io/plans/neume-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/neume-io-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/neume-io/llms/neume-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/neume-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/neume-io/well-known/neume-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/neume-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/neume-io/hosts/neume-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/neume-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/neume-io/vendors/neume-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/neume-io-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://neume.io/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://neume.io/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://neume.io/pricing
- group: company
  title: ''
  type: Blog
  url: https://neume.io/blog
- group: auth
  href: https://artifacts.apis.io/neume-io/security/neume-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/neume-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://neume.io/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://neume.io/
  reason: no-developer-program
  state: none
created: '2026-11-19'
description: 'neume-io is a company surfaced via the API Evangelist harvest backlog (source: mcp-registry) and added to the network as a stub for full-pipeline profiling.'
image: https://neume.io/og-image.jpg
layout: provider
modified: '2026-11-19'
name: Neume
nav: Providers
network: true
overview: 'Neume is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company.


  Neume''s developer surface includes pricing, engineering blog, and 9 more developer resources.'
plans:
- name: Neume Plans Pricing
  plan_count: 8
  slug: neume-io-plans-pricing
random_paper: 39
score:
  band: emerging
  composite: 14.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 14.43
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.28
  coverage:
    artifact_dirs: 10
    catalog_earned: 29.0
    catalog_earned_first_party: 12.0
    catalog_gap: 86.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 37.5
    operational_transparency: 0.0
  previous_composite: 14.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Neume Domain Security
  slug: neume-io-domain-security
  summary_line: TLSv1.3 · DMARC
slug: neume-io
tags:
- Company
website: https://neume.io/
---
