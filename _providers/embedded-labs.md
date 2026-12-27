---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
  href: https://artifacts.apis.io/embedded-labs/hosts/embedded-labs-hosts.yml
  title: ''
  type: Hosts
  url: hosts/embedded-labs-hosts.yml
- group: other
  href: https://artifacts.apis.io/embedded-labs/vendors/embedded-labs-vendors.yml
  title: ''
  type: Vendors
  url: vendors/embedded-labs-vendors.yml
- group: auth
  href: https://artifacts.apis.io/embedded-labs/security/embedded-labs-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/embedded-labs-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://embeddedlabs.ai/
- group: company
  title: ''
  type: Careers
  url: https://embeddedlabs.ai/about
created: '2026-12-15'
description: Embedded Labs is a San Francisco-based enterprise AI company (Y Combinator, Winter 2022) that designs and deploys custom AI solutions for enterprise workflows, with a focus on healthcare and life sciences organizations. The team embeds with customer staff through deep discovery, solution design, rapid prototyping and production deployment, building agentic AI systems such as accounts receivable and revenue cycle automation that analyzes denial codes, payer rules and claim history. Deployments offer enterprise security controls including RBAC, audit logging and configurable retention. Embedded Labs publishes no public API, developer documentation or SDKs; engagements start by booking an AI audit.
image: https://embeddedlabs.ai/favicon.svg
layout: provider
modified: '2026-12-15'
name: Embedded Labs
nav: Providers
network: true
overview: Embedded Labs is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Enterprise AI, AI Agents, and Healthcare.
plans:
- name: Embedded Labs Plans Pricing
  plan_count: 0
  slug: embedded-labs-plans-pricing
random_paper: 33
rate_limits:
- limit_count: 0
  name: Embedded Labs Rate Limits
  slug: embedded-labs-rate-limits
score:
  band: minimal
  composite: 3.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.33
      facet: regulatory
      mean: 12.1
      score: 3.2
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.49
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.5
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 3.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 3.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Embedded Labs Domain Security
  slug: embedded-labs-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: embedded-labs
tags:
- Company
- Artificial Intelligence
- Enterprise AI
- AI Agents
- Healthcare
- Life Sciences
- Revenue Cycle Management
- Consulting
website: https://embeddedlabs.ai/
---
