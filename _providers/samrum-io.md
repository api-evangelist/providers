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
- description: SAMRUM MCP provides a Model Context Protocol server for AI assistants to access family personality data and reports.
  name: SAMRUM MCP
  slug: samrum-mcp
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/samrum-io/plans/samrum-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/samrum-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/samrum-io/conformance/samrum-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/samrum-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/samrum-io/llms/samrum-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/samrum-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/samrum-io/well-known/samrum-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/samrum-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/samrum-io/hosts/samrum-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/samrum-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/samrum-io/vendors/samrum-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/samrum-io-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://samrum.io/en/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://samrum.io/en/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://samrum.io/en/pricing
- group: start
  title: ''
  type: DeveloperPortal
  url: https://samrum.io/en/developers/mcp
- group: company
  title: ''
  type: Blog
  url: https://samrum.io/blog
- group: auth
  href: https://artifacts.apis.io/samrum-io/security/samrum-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/samrum-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://samrum.io/
coverage:
  checked: '2026-11-23'
  detail: Developer portal pages are rendered via JavaScript, preventing machine‑readable spec discovery.
  evidence:
  - status: 200
    url: https://samrum.io/en/developers/mcp
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-23'
description: SAMRUM provides a structured conversation tool for families, offering a free test that reveals interpersonal patterns across partners, teenagers, children, and siblings. Users complete about 80 statements in roughly ten minutes, receiving personalized reports that highlight relational dynamics, strengths, and areas for improvement. The platform emphasizes privacy, ensuring individual responses remain private while delivering actionable insights for healthier family interactions.
image: https://samrum.io/api/og/site-card/da
layout: provider
modified: '2026-11-23'
name: SAMRUM
nav: Providers
network: true
overview: 'SAMRUM is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Family, Psychology, Relationships, Mental Health, and Software-as-a-Service.


  SAMRUM''s developer surface includes pricing, engineering blog, and 11 more developer resources.'
plans:
- name: SAMRUM Plans Pricing
  plan_count: 8
  slug: samrum-io-plans-pricing
random_paper: 2
score:
  band: emerging
  composite: 21.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.45
      facet: regulatory
      mean: 12.1
      score: 15.1
      weight: 0.15
    base: 21.15
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.6
  coverage:
    artifact_dirs: 12
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 21.6
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Health
    regime_id: health
    score: 15.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: SAMRUM Domain Security
  slug: samrum-io-domain-security
  summary_line: TLSv1.3 · DMARC
slug: samrum-io
tags:
- Family
- Psychology
- Relationships
- Mental Health
- Software-as-a-Service
website: https://samrum.io/
---
