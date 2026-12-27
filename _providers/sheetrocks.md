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
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
  score: 14.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://sheet.rocks/
- group: docs
  title: ''
  type: Documentation
  url: https://sheet.rocks/docs/
- group: auth
  href: https://artifacts.apis.io/sheetrocks/security/sheetrocks-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/sheetrocks-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/sheetrocks/security/sheetrocks-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/sheetrocks-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/sheetrocks/security/sheetrocks-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sheetrocks-domain-security.yml
created: '2026-07-17'
description: SheetRocks is a spreadsheet engine embedded directly into the business platforms teams already use. Branded "The Spreadsheet for Everywhere," it brings keyboard-driven data entry, formula-based analytics, and spreadsheet-in-the-loop workflows inside host applications such as Salesforce (live), WooCommerce and Gravity Forms (beta), and Shopify, HubSpot, and ServiceNow (announced). The product targets operators, analysts, and builders who want a familiar grid plus instant workflow invocation without leaving their platform of record. SheetRocks is a portfolio company of Bloomberg Beta. As of this enrichment pass it exposes no public REST/GraphQL API, OpenAPI specification, SDKs, or webhook surface; it does publish product documentation, a free sandbox, and a responsible security-disclosure policy.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/sheetrocks.png
layout: provider
modified: '2026-07-21'
name: SheetRocks
nav: Providers
network: true
overview: 'SheetRocks is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Spreadsheets, No-Code, Workflow Automation, and Salesforce.


  SheetRocks'' developer surface includes documentation and 4 more developer resources.'
random_paper: 3
score:
  band: minimal
  composite: 7.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.44
      facet: regulatory
      mean: 15.1
      score: 12.2
      weight: 0.15
    base: 7.92
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.48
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
    operational_transparency: 9.5
  previous_composite: 7.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/sheetrocks/sheetrocks-2026-09-02T155121.png
security:
- kind: domain-security
  name: SheetRocks Domain Security
  slug: sheetrocks-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: SheetRocks Vulnerability Disclosure
  slug: sheetrocks-vulnerability-disclosure
  summary_line: contact published
slug: sheetrocks
tags:
- Company
- Spreadsheets
- No-Code
- Workflow Automation
- Salesforce
- Embedded Analytics
- Business Applications
website: https://sheet.rocks/
---
