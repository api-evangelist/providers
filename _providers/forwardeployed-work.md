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
  band: agent-aware
  dimensions:
    agent_card: flavored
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for Forward Deployed Work, documented at https://cerebrixos.com/guides
  name: Forward Deployed Work API
  slug: forward-deployed-work-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/forwardeployed-work/plans/forwardeployed-work-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/forwardeployed-work-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/forwardeployed-work/llms/forwardeployed-work-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/forwardeployed-work-llms.txt
- group: other
  href: https://artifacts.apis.io/forwardeployed-work/a2a/forwardeployed-work-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/forwardeployed-work-a2a.yml
- group: agent
  href: https://artifacts.apis.io/forwardeployed-work/well-known/forwardeployed-work-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/forwardeployed-work-well-known.yml
- group: other
  href: https://artifacts.apis.io/forwardeployed-work/hosts/forwardeployed-work-hosts.yml
  title: ''
  type: Hosts
  url: hosts/forwardeployed-work-hosts.yml
- group: other
  href: https://artifacts.apis.io/forwardeployed-work/vendors/forwardeployed-work-vendors.yml
  title: ''
  type: Vendors
  url: vendors/forwardeployed-work-vendors.yml
- group: auth
  href: https://artifacts.apis.io/forwardeployed-work/security/forwardeployed-work-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/forwardeployed-work-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cerebrixos.com/
- group: docs
  title: ''
  type: Documentation
  url: https://cerebrixos.com/guides
- group: docs
  title: ''
  type: APIReference
  url: https://cerebrixos.com/guides
- group: start
  title: ''
  type: GettingStarted
  url: https://cerebrixos.com/guides/forward-deployed-in-finance
- group: operate
  title: ''
  type: Support
  url: https://cerebrixos.com/contact
- group: company
  title: ''
  type: Blog
  url: https://cerebrixos.com/blog
- group: operate
  title: ''
  type: Roadmap
  url: https://cerebrixos.com/roadmap
- group: commercial
  title: ''
  type: Pricing
  url: https://cerebrixos.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cerebrixos.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cerebrixos.com/privacy
coverage:
  checked: '2026-11-08'
  detail: Documentation is public but no machine‑readable OpenAPI, AsyncAPI, GraphQL, gRPC or WSDL spec was found.
  evidence:
  - status: 200
    url: https://cerebrixos.com/guides
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-08'
description: CerebrixOS provides forward‑deployed AI workforce solutions, offering AI‑enabled diagnosis, research, analysis, and delivery across finance, HR, supply‑chain, IT, marketing, sales, and manufacturing. Their platform delivers AI workforce tools, consulting, managed services, and software licenses to embed AI capabilities directly into enterprise processes, enabling process diagnostics, AI audits, simulations, and watchtower monitoring.
image: https://cerebrixos.com/assets/cerebrixos-logo.png
layout: provider
modified: '2026-11-08'
name: CerebrixOS
nav: Providers
network: true
overview: 'CerebrixOS is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include AI Workforce, Process Diagnostic, AI Process Audit, Simulation, and Judgement as a Service.


  CerebrixOS''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, and 11 more developer resources.'
plans:
- name: CerebrixOS Plans Pricing
  plan_count: 4
  slug: forwardeployed-work-plans-pricing
random_paper: 7
score:
  band: emerging
  composite: 24.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 24.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.27
  coverage:
    artifact_dirs: 14
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 64.3
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 24.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/forwardeployed-work/forwardeployed-work-2026-12-08T210538.png
security:
- kind: domain-security
  name: CerebrixOS Domain Security
  slug: forwardeployed-work-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: forwardeployed-work
tags:
- AI Workforce
- Process Diagnostic
- AI Process Audit
- Simulation
- Judgement as a Service
- Embedded Support
- Watchtower
- Sovereign Log Analysis
website: https://cerebrixos.com/
---
