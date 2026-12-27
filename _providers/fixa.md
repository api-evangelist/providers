---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 3.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/fixa/plans/fixa-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fixa-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/fixa/llms/fixa-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fixa-llms.txt
- group: other
  href: https://artifacts.apis.io/fixa/a2a/fixa-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/fixa-a2a.yml
- group: agent
  href: https://artifacts.apis.io/fixa/well-known/fixa-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fixa-well-known.yml
- group: other
  href: https://artifacts.apis.io/fixa/hosts/fixa-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fixa-hosts.yml
- group: other
  href: https://artifacts.apis.io/fixa/vendors/fixa-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fixa-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://fixa.dev/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fixa.dev/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://fixa.dev/pricing
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/fixadev
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.fixa.dev/quickstart
- group: docs
  title: ''
  type: Documentation
  url: https://docs.fixa.dev/
- group: auth
  href: https://artifacts.apis.io/fixa/security/fixa-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fixa-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.fixa.dev
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://www.fixa.dev
  reason: no-developer-program
  state: none
created: '2026-12-16'
description: Fixa is an AI software engineer platform that runs in the cloud, turning GitHub repositories or ideas into working code, testing UI, and opening pull requests automatically. It provides developers with a cloud‑based AI engineer that writes, runs, and validates code, accelerating software delivery and reducing manual effort.
image: https://fixa.dev/og-image.png?v=3
layout: provider
modified: '2026-12-16'
name: fixa
nav: Providers
network: true
overview: 'fixa is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company.


  fixa''s developer surface includes pricing, getting-started guide, documentation, and 11 more developer resources.'
plans:
- name: fixa Plans Pricing
  plan_count: 6
  slug: fixa-plans-pricing
random_paper: 24
score:
  band: emerging
  composite: 19.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.53
      facet: regulatory
      mean: 15.1
      score: 11.6
      weight: 0.15
    base: 19.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.14
  coverage:
    artifact_dirs: 10
    catalog_earned: 34.0
    catalog_earned_first_party: 12.0
    catalog_gap: 81.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 46.4
    operational_transparency: 4.8
  previous_composite: 19.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: fixa Domain Security
  slug: fixa-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: fixa
tags:
- Company
website: https://www.fixa.dev
---
