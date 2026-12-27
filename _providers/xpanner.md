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
- group: other
  href: https://artifacts.apis.io/xpanner/hosts/xpanner-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/xpanner-hosts.yml
- group: auth
  href: https://artifacts.apis.io/xpanner/security/xpanner-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/xpanner-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://xpanner.com/
- group: company
  title: ''
  type: Blog
  url: https://xpanner.com/media/
- group: company
  title: ''
  type: About
  url: https://xpanner.com/about/
- group: company
  title: ''
  type: Careers
  url: https://xpanner.com/about/career/
- group: start
  title: ''
  type: Demo
  url: https://xpanner.com/demo/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/xpanner/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@xpanner_global
- group: other
  title: ''
  type: Email
  url: mailto:hello@xpanner.com
- group: other
  title: ''
  type: EquityZen
  url: https://equityzen.com/company/xpanner
coverage:
  checked: '2026-12-25'
  detail: xpanner.com is a WordPress marketing site for X1 construction-automation hardware with no developer, docs or API link anywhere in its navigation or footer; the only machine surface is the generic WordPress /wp-json/ CMS endpoint, and account.xpanner.com is a customer login app (307 to /v2) with no published API documentation or contract.
  evidence:
  - status: 200
    url: https://xpanner.com/
  - status: 307
    url: https://account.xpanner.com/
  reason: no-developer-program
  state: none
created: '2026-12-25'
description: Xpanner builds Physical AI-powered construction automation for energy and AI infrastructure projects. Its X1 product line retrofits standard construction equipment with automation and robotics upgrades, including X1 Piling and X1 Piling R6 for automated, GNSS-guided pile driving on solar and battery projects, X1 Panel Lift for remote excavator-based solar panel installation, X1 Shake-Out for pile distribution, and an Automation-Ready Package. The company, with offices in the US and Korea, targets construction labor shortages and jobsite productivity. It publishes no public developer API or documentation; it was surfaced through a secondary-market (EquityZen) listing.
image: https://xpanner.com/wp-content/uploads/2025/08/02_Proven01.jpg
layout: provider
modified: '2026-12-25'
name: Xpanner
nav: Providers
network: true
overview: 'Xpanner is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Construction, Robotics, Automation, and Physical AI.


  Xpanner''s developer surface includes engineering blog, YouTube channel, and 9 more developer resources.'
random_paper: 4
score:
  band: minimal
  composite: 3.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.69
      facet: regulatory
      mean: 13.2
      score: 1.9
      weight: 0.15
    base: 5.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.59
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 1.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Xpanner Domain Security
  slug: xpanner-domain-security
  summary_line: TLSv1.2 · DMARC
slug: xpanner
tags:
- Company
- Construction
- Robotics
- Automation
- Physical AI
- Solar
- Energy Infrastructure
- Heavy Equipment
website: https://xpanner.com/
---
