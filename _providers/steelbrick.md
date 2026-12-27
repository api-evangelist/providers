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
  href: https://artifacts.apis.io/steelbrick/hosts/steelbrick-hosts.yml
  title: ''
  type: Hosts
  url: hosts/steelbrick-hosts.yml
- group: other
  title: Salesforce
  type: ParentCompany
  url: https://apis.io/providers/salesforce/
- group: auth
  href: https://artifacts.apis.io/steelbrick/security/steelbrick-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/steelbrick-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.steelbrick.com
coverage:
  checked: '2026-11-25'
  detail: SteelBrick was absorbed into Salesforce CPQ; http://www.steelbrick.com 301-redirects to salesforce.com/products/cpq/overview/ and the HTTPS hosts do not answer, so no independent API surface exists.
  evidence:
  - status: 301
    url: http://www.steelbrick.com/
  - status: 0
    url: https://www.steelbrick.com/
  reason: defunct
  state: none
created: '2026-07-17'
description: 'SteelBrick was a Configure-Price-Quote (CPQ) SaaS vendor backed by IVP and Shasta Ventures before it was acquired by Salesforce (announced December 2015, closed 2016) and folded into the product now shipped as Salesforce CPQ (formerly Salesforce Revenue Cloud). The steelbrick.com domain is no longer an independent surface: its apex 301-redirects to salesforce.com/sales/cpq/ and the www host serves a broken default CloudFront certificate. There is no standalone SteelBrick developer portal, documentation, or public API — any live API surface belongs to Salesforce CPQ. This profile is retained as a portfolio lead / acquisition record; enrichment found no independent API artifacts to harvest.'
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/steelbrick.png
layout: provider
modified: '2026-11-25'
name: Steelbrick
nav: Providers
network: true
overview: Steelbrick is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Enterprise Saas, CPQ, Quote-to-Cash, and Sales.
random_paper: 24
score:
  band: minimal
  composite: 2.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.1
      facet: regulatory
      mean: 15.1
      score: 1.1
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.72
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
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 2.7
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/steelbrick/steelbrick-2026-09-02T160830.png
security:
- kind: domain-security
  name: Steelbrick Domain Security
  slug: steelbrick-domain-security
  summary_line: DMARC
slug: steelbrick
tags:
- Company
- Enterprise Saas
- CPQ
- Quote-to-Cash
- Sales
- Acquired
- Salesforce
website: https://www.steelbrick.com
---
