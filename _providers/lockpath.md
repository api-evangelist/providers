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
- description: LockPath provides a risk and compliance API documented on the NAVEX site.
  name: LockPath API
  slug: lockpath-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/lockpath/llms/lockpath-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lockpath-llms.txt
- group: other
  href: https://artifacts.apis.io/lockpath/hosts/lockpath-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lockpath-hosts.yml
- group: other
  href: https://artifacts.apis.io/lockpath/vendors/lockpath-vendors.yml
  title: ''
  type: Vendors
  url: vendors/lockpath-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.navex.com/de-de/privacy-statement/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/LockPath
- group: auth
  href: https://artifacts.apis.io/lockpath/security/lockpath-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lockpath-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.lockpath.com/
coverage:
  checked: '2026-12-06'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other contract was found on the provider's hosts.
  evidence:
  - status: 0
    url: https://api.lockpath.com/openapi.json
  - status: 307
    url: https://api.navex.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-06'
description: LockPath provides risk and compliance software solutions, historically offering tools for governance, risk management, and compliance automation. The company focuses on integrating policy management, incident response, and audit workflows into a unified platform, aiming to help enterprises streamline regulatory adherence and internal controls. Its offerings have evolved to include AI‑enhanced risk assessment and automated policy enforcement, targeting sectors such as finance, healthcare, and manufacturing. LockPath’s solutions are designed for scalability and integration with existing enterprise systems, delivering dashboards, reporting, and actionable insights to reduce compliance overhead and improve governance outcomes.
image: https://cdn.navex.com/image/upload/c_fill,g_auto,ar_1.91/v1795012579/product-visuals/multi-product/NAVEX-Homepage-Product_screens.svg
layout: provider
modified: '2026-12-06'
name: LockPath
nav: Providers
network: true
overview: LockPath is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Risk Management, Compliance, Governance, and Software.
random_paper: 14
score:
  band: minimal
  composite: 7.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.38
      facet: regulatory
      mean: 15.1
      score: 5.9
      weight: 0.15
    base: 8.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.37
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 64.3
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 7.4
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 5.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lockpath/lockpath-2026-12-08T225140.png
security:
- kind: domain-security
  name: LockPath Domain Security
  slug: lockpath-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: lockpath
tags:
- Company
- Risk Management
- Compliance
- Governance
- Software
website: https://www.lockpath.com/
---
