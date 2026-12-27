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
- description: In the iFoodDS Trace Exchange program you can share FDA FSMA 204 key data elements (KDEs) with the iFoodDS API.
  name: iFoodDS Trace Exchange API
  slug: ifoodds-trace-exchange-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/ifoodds/llms/ifoodds-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ifoodds-llms.txt
- group: other
  href: https://artifacts.apis.io/ifoodds/hosts/ifoodds-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ifoodds-hosts.yml
- group: other
  href: https://artifacts.apis.io/ifoodds/vendors/ifoodds-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ifoodds-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.ifoodds.com/resources/news/
- group: other
  title: ''
  type: Leadership
  url: https://www.ifoodds.com/about-us/leadership/
- group: company
  title: ''
  type: Blog
  url: https://www.ifoodds.com/resources/blog/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.ifoodds.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/iFoodDS
- group: auth
  href: https://artifacts.apis.io/ifoodds/security/ifoodds-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ifoodds-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.ifoodds.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ifoodds.com/privacy-policy
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: 403
    url: https://info.ifoodds.com/mcp
  - status: 200
    url: https://www.ifoodds.com
  - status: 200
    url: https://www.nasdaqprivatemarket.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-03'
description: iFoodDS provides traceability and food safety software solutions for the food supply chain, helping companies meet FSMA 204 compliance, share data across partners, and improve product quality and safety. Their Trace Exchange platform connects suppliers, distributors, processors, and retailers to enable real‑time visibility and regulatory reporting.
layout: provider
modified: '2026-12-03'
name: iFoodDS
nav: Providers
network: true
overview: 'iFoodDS is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Traceability, Food Safety, Software-as-a-Service, Supply Chain, and FSMA 204.


  iFoodDS''s developer surface includes engineering blog, documentation, and 9 more developer resources.'
random_paper: 24
score:
  band: minimal
  composite: 9.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.21
      facet: regulatory
      mean: 15.1
      score: 7.0
      weight: 0.15
    base: 11.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.86
  coverage:
    artifact_dirs: 10
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 64.3
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.9
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ifoodds/ifoodds-2026-12-08T215917.png
security:
- kind: domain-security
  name: iFoodDS Domain Security
  slug: ifoodds-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: ifoodds
tags:
- Traceability
- Food Safety
- Software-as-a-Service
- Supply Chain
- FSMA 204
- Food Industry
- Cloud Software
website: https://www.ifoodds.com
---
