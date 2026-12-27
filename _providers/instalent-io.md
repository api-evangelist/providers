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
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Instalent provides AI‑powered recruiting platform APIs as described on their website. No machine‑readable OpenAPI/GraphQL/AsyncAPI spec was found.
  name: Instalent API
  slug: instalent-api
artifact_total: 3
common:
- group: docs
  title: ''
  type: Documentation
  url: https://instalent.io/blog/tag/guides
- group: commercial
  href: https://artifacts.apis.io/instalent-io/plans/instalent-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/instalent-io-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/instalent-io/llms/instalent-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/instalent-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/instalent-io/well-known/instalent-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/instalent-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/instalent-io/hosts/instalent-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/instalent-io-hosts.yml
- group: auth
  title: ''
  type: Security
  url: https://instalent.io/security
- group: start
  title: ''
  type: Login
  url: https://instalent.io/auth/login
- group: auth
  href: https://artifacts.apis.io/instalent-io/security/instalent-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/instalent-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://instalent.io/
- group: commercial
  title: ''
  type: Pricing
  url: https://instalent.io/pricing
- group: company
  title: ''
  type: Blog
  url: https://instalent.io/blog
- group: operate
  title: ''
  type: Support
  url: https://instalent.io/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://instalent.io/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://instalent.io/legal/privacy-policy
coverage:
  checked: '2026-11-12'
  detail: No OpenAPI, GraphQL, AsyncAPI, gRPC, or WSDL contracts were discovered despite public documentation.
  evidence:
  - status: 404
    url: https://api.instalent.io/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-12'
description: Instalent provides an AI‑powered recruiting platform that automates candidate sourcing, contact enrichment, scoring, and multichannel outreach. Built for recruiters, it consolidates the entire hiring pipeline—from sourcing to ATS sync—into a single SaaS solution, offering integrations with Greenhouse, Lever, TeamTailor, and RecruiterFlow.
image: https://instalent.io/opengraph-image.png
layout: provider
modified: '2026-11-12'
name: Instalent
nav: Providers
network: true
overview: 'Instalent is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Recruiting, Artificial Intelligence, Software-as-a-Service, Candidate Sourcing, and Outreach.


  Instalent''s developer surface includes documentation, pricing, engineering blog, support, and 10 more developer resources.'
plans:
- name: Instalent Plans Pricing
  plan_count: 3
  slug: instalent-io-plans-pricing
random_paper: 39
score:
  band: emerging
  composite: 13.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.55
      facet: regulatory
      mean: 15.1
      score: 11.4
      weight: 0.15
    base: 13.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.12
  coverage:
    artifact_dirs: 11
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.1
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/instalent-io/instalent-io-2026-12-08T220807.png
security:
- kind: domain-security
  name: Instalent Domain Security
  slug: instalent-io-domain-security
  summary_line: TLSv1.3
slug: instalent-io
tags:
- Recruiting
- Artificial Intelligence
- Software-as-a-Service
- Candidate Sourcing
- Outreach
website: https://instalent.io/
---
