---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  - '{''url'': ''http://www.cloudcraze.com/'', ''status'': 301, ''note'': ''declared website redirects to https://www.salesforce.com/commerce/b2b-ecommerce/?bc=DB — a different registrable domain (cloudcraze.com -> salesforce.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
  url: http://www.cloudcraze.com/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.salesforce.com/docs/atlas.en-us.b2b_commerce_dev_guide.meta/b2b_commerce_dev_guide/cloudcraze_js.htm
- group: auth
  href: https://artifacts.apis.io/cloudcraze/security/cloudcraze-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cloudcraze-domain-security.yml
created: '2026-07-17'
description: CloudCraze was an enterprise B2B commerce platform built natively on the Salesforce Platform, letting businesses launch online B2B storefronts fast and scale them on top of Salesforce CRM data. Brands including Coca-Cola, Cummins, Ecolab, Land O' Lakes, and WABCO ran global B2B commerce on it. Salesforce acquired CloudCraze in 2018 and folded it into the Salesforce B2B Commerce product line (now the legacy "B2B Commerce for Visualforce" managed package), where its Apex/JavaScript developer surface continues to be documented on Salesforce Developers. CloudCraze no longer operates as an independent company or developer portal — www.cloudcraze.com redirects to Salesforce B2B Commerce.
image: https://logo.clearbit.com/cloudcraze.com
layout: provider
modified: '2026-07-18'
name: CloudCraze
nav: Providers
network: true
overview: 'CloudCraze is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, B2B Commerce, E-Commerce, Salesforce, and CRM.


  CloudCraze''s developer surface includes documentation and 2 more developer resources.'
random_paper: 28
score:
  band: minimal
  composite: 4.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.93
      facet: regulatory
      mean: 15.1
      score: 2.2
      weight: 0.15
    base: 6.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.75
  coverage:
    artifact_dirs: 4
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
    developer_ergonomics: 9.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 4.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cloudcraze/cloudcraze-2026-07-25T205658.png
security:
- kind: domain-security
  name: CloudCraze Domain Security
  slug: cloudcraze-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: cloudcraze
tags:
- Company
- B2B Commerce
- E-Commerce
- Salesforce
- CRM
- Commerce Platform
- Acquired
website: http://www.cloudcraze.com/
---
