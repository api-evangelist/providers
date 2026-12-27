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
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: half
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
  score: 28.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/hub-group/security/hub-group-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hub-group-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/hub-group
- group: company
  title: ''
  type: Website
  url: https://www.hub-group.com
- group: start
  title: ''
  type: CustomerPortal
  url: https://www.hub-group.com
- group: design
  href: https://artifacts.apis.io/hub-group/rules/hub-group-rules.yml
  title: ''
  type: Rules
  url: rules/hub-group-rules.yml
- group: agent
  title: ''
  type: LlmsText
  url: https://hub-group.com/llms.txt
created: '2026-03-24'
description: HUB is a global leader in multifunction pole design and street infrastructure, supplying over 1,000 pieces of urban infrastructure worldwide. With 20+ years of experience, HUB excels in integrating digital devices and data analytics into innovative urban solutions. Partnered with Valmont Industries, HUB delivers high-quality infrastructure for public spaces, including telecommunications poles, monopoles, steel jackets, and head frames.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/hub-group.png
layout: provider
mcp_servers:
- description: Remote MCP server at www.hub-group.com over HTTP; 10 tools listed.
  name: HUB Group MCP Server
  slug: hub-group
modified: '2026-04-28'
name: HUB Group
nav: Providers
network: true
overview: 'HUB Group is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Infrastructure, Smart City, Street Infrastructure, Telecommunications, and Urban Design.


  The HUB Group catalog on APIs.io includes 1 Spectral governance ruleset.'
press:
- date: ''
  title: Form 10-K for HUB Group INC filed 02/27/2024
  url: https://investors.hubgroup.com/static-files/1aa0fa85-baaf-48ec-ac6e-f41d7384e7d0
- date: ''
  title: The Way Ahead
  url: https://www.hubgroup.com/thewayahead/
- date: ''
  title: Hub Group (HUBG) Shares Crater Amid Admitted Improper ...
  url: https://www.prnewswire.com/news-releases/hub-group-hubg-shares-crater-amid-admitted-improper-accounting--hagens-berman-302686811.html
- date: ''
  title: Supply Chain Logistics Technology
  url: https://www.hubgroup.com/supply-chain-logistics-technology/
- date: ''
  title: Hub Group Using AI, Machine Learning for Real-Time ...
  url: https://www.truckinginfo.com/news/hub-group-using-ai-machine-learning-for-real-time-visibility-of-shipments
random_paper: 1
rules:
- authorship: unmarked
  effective_rule_count: 0
  extends: []
  name: HUB Group API Rules
  rule_count: 0
  severity_counts:
    error: 0
    hint: 0
    info: 0
    warn: 0
  slug: hub-group-rules
score:
  band: minimal
  composite: 3.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.78
      facet: regulatory
      mean: 20.4
      score: 1.9
      weight: 0.15
    base: 5.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.06
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 58.3
    operational_transparency: 0.0
  previous_composite: 3.1
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 1.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hub-group/hub-group-2026-06-20T182920.png
security:
- kind: domain-security
  name: HUB Group Domain Security
  slug: hub-group-domain-security
  summary_line: TLSv1.3 · HSTS
slug: hub-group
tags:
- Infrastructure
- Smart City
- Street Infrastructure
- Telecommunications
- Urban Design
- Fortune 1000
website: https://www.hub-group.com
---
