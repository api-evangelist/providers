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
- description: 'The Demandware commerce platform API surface as it continues under Salesforce after the 2016 acquisition: the B2C Commerce API (SCAPI: Shopper, Admin and SLAS APIs) documented on developer.salesforce.'
  name: Salesforce B2C Commerce API (formerly Demandware)
  slug: salesforce-b2c-commerce-api-formerly-demandware
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/demandware-com/hosts/demandware-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/demandware-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/demandware-com/vendors/demandware-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/demandware-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/demandware-com/security/demandware-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/demandware-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: http://www.demandware.com/
coverage:
  checked: '2026-12-15'
  detail: Demandware ceased to exist as an independent company when Salesforce acquired it in 2016; www.demandware.com answers 403 with no docs, spec or MCP of its own, and the surviving API (Salesforce B2C Commerce API, templated base {shortCode}.api.commercecloud.salesforce.com) is published by Salesforce and profiled under the demandware and salesforce-commerce-cloud slugs.
  evidence:
  - status: 403
    url: https://www.demandware.com/
  - status: 301
    url: https://demandware.com/
  - status: 403
    url: https://www.demandware.com/mcp
  - status: 200
    url: https://www.salesforce.com/news/wp-json/wp/v2/sf_press_release/20819
  - status: 200
    url: https://developer.salesforce.com/docs/commerce/commerce-api/guide
  reason: defunct
  state: none
created: '2026-12-15'
description: Demandware was a Burlington, Massachusetts cloud commerce company (formerly SSE Holdings) whose software-as-a-service ecommerce platform ran retail storefronts. Salesforce signed a definitive agreement to acquire Demandware on 2016-06-01, and the platform now continues as Salesforce B2C Commerce within Commerce Cloud. The legacy demandware.com host no longer serves a site (Akamai edge error to both plain and browser requests). Harvested via vc-portfolio (backed by general-catalyst); see also the demandware and salesforce-commerce-cloud profiles.
layout: provider
modified: '2026-12-15'
name: Demandware
nav: Providers
network: true
overview: Demandware is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Commerce, E-Commerce, Retail, and Software-as-a-Service.
random_paper: 12
score:
  band: minimal
  composite: 6.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.85
      facet: regulatory
      mean: 15.1
      score: 2.8
      weight: 0.15
    base: 8.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.27
  coverage:
    artifact_dirs: 7
    catalog_earned: 35.0
    catalog_earned_first_party: 0.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.5
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 62.5
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 5.8
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Demandware Domain Security
  slug: demandware-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: demandware-com
tags:
- Company
- Commerce
- E-Commerce
- Retail
- Software-as-a-Service
- Acquired
website: http://www.demandware.com/
---
