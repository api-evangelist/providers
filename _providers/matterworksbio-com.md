---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
  source:
  - authentication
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
    cli: false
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Matterworks platform API (no public machine‑readable specification found).
  name: Matterworks API
  slug: matterworks-api
artifact_total: 5
common:
- group: other
  href: https://artifacts.apis.io/matterworksbio-com/hosts/matterworksbio-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/matterworksbio-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/matterworksbio-com/vendors/matterworksbio-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/matterworksbio-com-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/matterworksbio
- group: auth
  href: https://artifacts.apis.io/matterworksbio-com/security/matterworksbio-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/matterworksbio-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.matterworksbio.com/
- group: company
  title: ''
  type: Blog
  url: https://www.matterworksbio.com/news-insights
coverage:
  checked: '2026-10-29'
  detail: No public OpenAPI, AsyncAPI, GraphQL, or other machine‑readable API specification was found on the provider's website or documented hosts.
  evidence:
  - status: 404
    url: https://www.matterworks.ai/openapi.json
  - status: 404
    url: https://www.matterworks.ai/.well-known/agent-card.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-29'
description: Matterworks is an AI-driven platform that transforms biology by applying predictive omics and frontier AI to accelerate drug discovery, safety, and manufacturing. Their platform aims to make biological outcomes foreseeable, reducing the high failure rates and costs of drug development. By integrating large-scale omics data with machine learning, Matterworks provides insights that guide research and development across the life sciences pipeline.
image: https://framerusercontent.com/images/EzzcVsOCX5scOlfonoIaR499SWw.png?width=2008&height=381
layout: provider
modified: '2026-10-29'
name: Matterworks
nav: Providers
network: true
overview: 'Matterworks is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Biology, Life Sciences, and Predictive Omics.


  Matterworks'' developer surface includes engineering blog and 5 more developer resources.'
plans:
- name: Matterworks Plans Pricing
  plan_count: 0
  slug: matterworksbio-com-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 0
  name: Matterworks Rate Limits
  slug: matterworksbio-com-rate-limits
score:
  band: minimal
  composite: 6.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.56
      facet: regulatory
      mean: 12.1
      score: 1.7
      weight: 0.15
    base: 7.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.95
  coverage:
    artifact_dirs: 23
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 64.3
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 6.0
  provenance:
    conformance: unknown
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 1.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/matterworksbio-com/matterworksbio-com-2026-11-03T135352.png
security:
- kind: authentication
  name: Matterworks Authentication
  slug: matterworksbio-com-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Matterworks Domain Security
  slug: matterworksbio-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: matterworksbio-com
tags:
- Company
- Artificial Intelligence
- Biology
- Life Sciences
- Predictive Omics
- Drug Discovery
website: https://www.matterworksbio.com/
---
