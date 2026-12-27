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
  url: https://www.nlyte.com/
- group: company
  title: ''
  type: Blog
  url: https://www.nlyte.com/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.nlyte.com/company/pricing/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.nlyte.com/privacy-policy/
- group: operate
  title: ''
  type: Support
  url: https://www.nlyte.com/support/customer-support/
- group: auth
  href: https://artifacts.apis.io/nlyte/security/nlyte-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/nlyte-domain-security.yml
- group: other
  href: https://artifacts.apis.io/nlyte/privacy/nlyte-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/nlyte-privacy-policy.yml
created: '2026-07-17'
description: nlyte is an enterprise Data Center Infrastructure Management (DCIM) software provider, now part of Carrier, that helps organizations discover, model, and manage physical and virtual data-center assets, capacity, power, cooling, connectivity, and operational workflows across facilities. Nlyte products expose REST APIs (including the NgageAPI / Ngauge web service) plus a portfolio of pre-built bi-directional connectors for CMDB, ITSM, service desk, virtualization, and building-management systems. The API is delivered to customers through the Nlyte customer portal rather than a public developer program, so there is no open developer portal, OpenAPI definition, or self-serve sign-up.
image: https://www.nlyte.com/web/wp-content/uploads/2019/05/logo.png
layout: provider
modified: '2026-07-20'
name: nlyte
nav: Providers
network: true
overview: 'nlyte is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Data Center, DCIM, Infrastructure Management, and Asset Management.


  nlyte''s developer surface includes engineering blog, pricing, support, and 4 more developer resources.'
random_paper: 36
score:
  band: minimal
  composite: 8.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.55
      facet: regulatory
      mean: 15.1
      score: 4.8
      weight: 0.15
    base: 10.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.94
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 8.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/nlyte/nlyte-2026-08-07T185353.png
security:
- kind: domain-security
  name: nlyte Domain Security
  slug: nlyte-domain-security
  summary_line: TLSv1.3 · DMARC
slug: nlyte
tags:
- Company
- Data Center
- DCIM
- Infrastructure Management
- Asset Management
- IT Operations
- Connectors
- REST API
website: https://www.nlyte.com/
---
