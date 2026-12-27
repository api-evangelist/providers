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
    auth_clarity: served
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
  score: 6.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/hivewatch/llms/hivewatch-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hivewatch-llms.txt
- group: agent
  href: https://artifacts.apis.io/hivewatch/well-known/hivewatch-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hivewatch-well-known.yml
- group: other
  href: https://artifacts.apis.io/hivewatch/hosts/hivewatch-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hivewatch-hosts.yml
- group: other
  href: https://artifacts.apis.io/hivewatch/vendors/hivewatch-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hivewatch-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hivewatch.com/terms/
- group: auth
  title: ''
  type: Security
  url: https://hivewatch.com/security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hivewatch.com/privacy-policy/
- group: company
  title: ''
  type: Blog
  url: https://hivewatch.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/hivewatch
- group: auth
  href: https://artifacts.apis.io/hivewatch/security/hivewatch-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hivewatch-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hivewatch.com/
coverage:
  checked: '2026-12-03'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were discoverable at the provider's API host.
  evidence:
  - status: 0
    url: https://api.hivewatch.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-03'
description: HiveWatch provides an intelligent physical security orchestration platform that unifies incident management, alert automation, risk identification, and AI-driven operations across enterprises. Their mission is to empower organizations to protect people through proactive, data‑driven security solutions, offering a GSOC operating system, AI operator, and industry‑specific insights for sectors such as retail, finance, healthcare, and energy. The company is headquartered in El Segundo, California, and serves global customers with a focus on reducing complexity and improving response times.
layout: provider
modified: '2026-12-03'
name: HiveWatch
nav: Providers
network: true
overview: 'HiveWatch is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Physical Security, Security Operations, AI Security, Incident Management, and Alert Automation.


  HiveWatch''s developer surface includes engineering blog and 10 more developer resources.'
random_paper: 3
score:
  band: emerging
  composite: 11.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.84
      facet: regulatory
      mean: 15.1
      score: 20.7
      weight: 0.15
    base: 10.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.74
  coverage:
    artifact_dirs: 11
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 51.8
    operational_transparency: 14.3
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
  previous_composite: 11.7
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hivewatch/hivewatch-2026-12-08T214815.png
security:
- kind: domain-security
  name: HiveWatch Domain Security
  slug: hivewatch-domain-security
  summary_line: TLSv1.3 · DMARC
slug: hivewatch
tags:
- Physical Security
- Security Operations
- AI Security
- Incident Management
- Alert Automation
- Risk Identification
- Security Technology Optimization
website: https://hivewatch.com/
---
