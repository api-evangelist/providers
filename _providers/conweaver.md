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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Conweaver provides a knowledge graph platform; API details are documented on their Knowledge Hub.
  name: Conweaver API
  slug: conweaver-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/conweaver/hosts/conweaver-hosts.yml
  title: ''
  type: Hosts
  url: hosts/conweaver-hosts.yml
- group: other
  href: https://artifacts.apis.io/conweaver/vendors/conweaver-vendors.yml
  title: ''
  type: Vendors
  url: vendors/conweaver-vendors.yml
- group: auth
  href: https://artifacts.apis.io/conweaver/security/conweaver-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/conweaver-domain-security.yml
- group: docs
  title: ''
  type: Documentation
  url: https://conweaver.com/de/knowledge-hub
- group: operate
  title: ''
  type: Support
  url: https://conweaver.com/de/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://conweaver.com/de/agb
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://conweaver.com/de/data-privacy
- group: company
  title: ''
  type: Blog
  url: https://conweaver.com/de/events-overview
coverage:
  checked: '2026-11-30'
  detail: The developer hub pages are rendered with JavaScript and provide no machine‑readable OpenAPI, GraphQL or other contract.
  evidence:
  - status: 200
    url: https://conweaver.com/de/knowledge-hub
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-29'
description: Conweaver GmbH provides an enterprise knowledge graph platform for complex engineering products. Their solution integrates linked data, generative AI, digital twins, and data fabric to enable smart services, predictive maintenance, and supply chain optimization across industries such as automotive, aerospace, and process engineering. The company focuses on connected engineering, digital production, and knowledge-driven product lifecycle management, offering a suite of tools for data integration, analytics, and AI-driven insights.
layout: provider
modified: '2026-11-29'
name: CONWEAVER GmbH
nav: Providers
network: true
overview: 'CONWEAVER GmbH is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Knowledge Graph, Engineering, Artificial Intelligence, Digital Twin, and Data Integration.


  CONWEAVER GmbH''s developer surface includes documentation, support, engineering blog, and 5 more developer resources.'
random_paper: 10
score:
  band: minimal
  composite: 11.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 12.02
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.11
  coverage:
    artifact_dirs: 9
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 53.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: CONWEAVER GmbH Domain Security
  slug: conweaver-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: conweaver
tags:
- Knowledge Graph
- Engineering
- Artificial Intelligence
- Digital Twin
- Data Integration
- Supply Chain
---
