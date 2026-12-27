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
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Machine-readable routes into the Justorder commerce environment.
  name: Justorder Commerce API
  slug: justorder-commerce-api
- baseURL: https://justorder.com
  baseurl_source: declared
  description: Machine-readable routes into the JustOrder commerce environment.
  name: JustOrder Commerce Api API
  slug: justorder-commerce-api-api
artifact_total: 4
common:
- group: design
  href: https://artifacts.apis.io/justorder/rules/justorder-rules.yml
  title: ''
  type: Spectral
  url: rules/justorder-rules.yml
- group: design
  href: https://artifacts.apis.io/justorder/conformance/justorder-conformance.yml
  title: ''
  type: Conformance
  url: conformance/justorder-conformance.yml
- group: other
  href: https://artifacts.apis.io/justorder/hosts/justorder-hosts.yml
  title: ''
  type: Hosts
  url: hosts/justorder-hosts.yml
- group: auth
  href: https://artifacts.apis.io/justorder/security/justorder-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/justorder-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://justorder.com
created: '2026-12-04'
description: Justorder provides a platform for autonomous agents to perform commerce. The service enables agents to discover, purchase, and manage products through an API-driven marketplace. It focuses on integrating AI-driven workflows with e‑commerce capabilities, offering endpoints for catalog browsing, order creation, payment processing, and fulfillment tracking. The company aims to simplify agent‑centric transactions and supports extensible integrations for various autonomous applications.
layout: provider
modified: '2026-12-04'
name: Justorder
nav: Providers
network: true
overview: 'Justorder publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including Commerce Api API, and 1 more. Tagged areas include Company, Artificial Intelligence, Commerce, Marketplace, and Autonomous Agents.


  The Justorder catalog on APIs.io includes 1 Spectral governance ruleset.'
random_paper: 34
rules:
- authorship: generated
  effective_rule_count: 57
  extends:
  - spectral:oas
  name: Justorder API Rules
  rule_count: 16
  severity_counts:
    error: 14
    hint: 0
    info: 1
    warn: 1
  slug: justorder-rules
score:
  band: emerging
  composite: 16.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.62
      facet: regulatory
      mean: 15.1
      score: 4.3
      weight: 0.15
    base: 18.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.64
  coverage:
    artifact_dirs: 12
    catalog_earned: 39.5
    catalog_earned_first_party: 0.0
    catalog_gap: 75.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 39.3
    developer_ergonomics: 0.0
    discoverability: 62.5
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.6
  provenance:
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/justorder/justorder-2026-12-08T222235.png
security:
- kind: domain-security
  name: Justorder Domain Security
  slug: justorder-domain-security
  summary_line: TLSv1.3
slug: justorder
tags:
- Company
- Artificial Intelligence
- Commerce
- Marketplace
- Autonomous Agents
website: https://justorder.com
---
