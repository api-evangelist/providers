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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 6.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/productpillars-com/llms/productpillars-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/productpillars-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/productpillars-com/well-known/productpillars-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/productpillars-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/productpillars-com/hosts/productpillars-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/productpillars-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/productpillars-com/vendors/productpillars-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/productpillars-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/productpillars-com/security/productpillars-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/productpillars-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://productpillars.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.productpillars.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.productpillars.com/auth/signup
- group: start
  title: ''
  type: Login
  url: https://www.productpillars.com/auth/login
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.productpillars.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.productpillars.com/terms
coverage:
  checked: '2026-11-22'
  detail: Documentation is rendered as a JavaScript single‑page app with no publicly available OpenAPI or other machine‑readable contract.
  evidence:
  - status: 200
    url: https://www.productpillars.com
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-21'
description: Product Pillars provides a web-based tool for drawing flowcharts that output Mermaid markdown, enabling easy sharing and integration with AI agents. The service offers a focused canvas for creating diagrams, supports free sign‑up, and emphasizes privacy and terms transparency. It is built by Robot Heart and targets both human users and automated agents.
image: https://www.productpillars.com/og.png
layout: provider
modified: '2026-11-21'
name: Product Pillars
nav: Providers
network: true
overview: 'Product Pillars is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Flowcharts, Mermaid, Diagram, and Artificial Intelligence.


  Product Pillars'' developer surface includes documentation, getting-started guide, and 9 more developer resources.'
random_paper: 12
score:
  band: emerging
  composite: 14.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.08
      facet: regulatory
      mean: 15.1
      score: 7.9
      weight: 0.15
    base: 15.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.18
  coverage:
    artifact_dirs: 8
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
    developer_ergonomics: 20.9
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Product Pillars Domain Security
  slug: productpillars-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: productpillars-com
tags:
- Company
- Flowcharts
- Mermaid
- Diagram
- Artificial Intelligence
- Software-as-a-Service
website: https://productpillars.com/
---
