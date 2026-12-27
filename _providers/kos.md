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
api_count: 0
artifact_total: 1
common:
- group: company
  title: ''
  type: Website
  url: https://kos.ai
- group: company
  title: ''
  type: Blog
  url: https://www.kos.ai/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.kos.ai/privacy
- group: company
  title: ''
  type: Careers
  url: https://www.kos.ai/careers
- group: start
  title: ''
  type: Demo
  url: https://www.kos.ai/demo
- group: learn
  title: ''
  type: Video
  url: https://www.youtube.com/watch?v=J3QME5Xziuk
- group: auth
  href: https://artifacts.apis.io/kos/security/kos-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kos-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/kos/llms/kos-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kos-llms.txt
- group: other
  href: https://artifacts.apis.io/kos/privacy/kos-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/kos-privacy-policy.yml
created: '2026-07-17'
description: 'Kos (Kosai, Inc.) builds what it calls the world''s first virtual finance employee: an AI agent given its own workstation, org identity, software licenses, RBAC and audit logs, which completes finance and back-office workflows for capital- and inventory-heavy operators across datacenters, defense, energy, long-lead equipment, space and contracting. Kos reviews pay applications and vendor invoices line-by-line against GMP contracts, catching missing backup, overbills and calculation errors; generates, routes and closes out purchase orders inside a customer''s ERP; and is taught new workflows over screenshare like a new hire. It is reached over email, Slack, Teams, phone and Zoom rather than through a UI, app or public API. Founded by Tanuj and Mani, who met as graduate researchers at Stanford under Sachin Katti; backed by 8VC, XYZ Ventures, MVP Ventures and Launch, with advisors including former Equinix CFO Keith Taylor. Headquartered in San Francisco, California.'
image: https://cdn.prod.website-files.com/693848b70de88417d240f967/69e5c1a9c83db668e253985d_webclip.png
layout: provider
modified: '2026-07-19'
name: Kos
nav: Providers
network: true
overview: 'Kos is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, AI Agents, Agentic Workflows, and Finance.


  Kos'' developer surface includes engineering blog and 8 more developer resources.'
random_paper: 13
score:
  band: minimal
  composite: 7.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.28
      facet: regulatory
      mean: 15.1
      score: 6.6
      weight: 0.15
    base: 8.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.29
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 7.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kos/kos-2026-07-25T224233.png
security:
- kind: domain-security
  name: Kos Domain Security
  slug: kos-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: kos
tags:
- Company
- Artificial Intelligence
- AI Agents
- Agentic Workflows
- Finance
- Accounts Payable
- Enterprise Software
- Data Center
- Infrastructure
website: https://kos.ai
---
