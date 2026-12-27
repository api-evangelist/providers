---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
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
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 4
  human_in_the_loop: 0
  name: Stacker Agentic Access
  operation_count: 10
  slug: stacker-agentic-access
  summary_line: 10 operations · 4 acting
api_count: 1
apis:
- baseURL: https://api.go.stackerhq.com
  baseurl_source: declared
  description: Manage Stacker accounts
  name: Stacker Accounts API
  slug: stacker-accounts-api
- baseURL: https://api.go.stackerhq.com
  baseurl_source: declared
  description: Health check and connectivity test
  name: Stacker Hello API
  slug: stacker-hello-api
- baseURL: https://api.go.stackerhq.com
  baseurl_source: declared
  description: Manage objects (tables) within a stack
  name: Stacker Objects API
  slug: stacker-objects-api
- baseURL: https://api.go.stackerhq.com
  baseurl_source: declared
  description: CRUD operations on records within an object
  name: Stacker Records API
  slug: stacker-records-api
artifact_total: 23
collections:
- collection_type: open
  name: Stacker Accounts API
  slug: open-stacker-accounts-api
- collection_type: open
  name: Stacker Accounts Hello API
  slug: open-stacker-hello-api
- collection_type: open
  name: Stacker Accounts Objects API
  slug: open-stacker-objects-api
- collection_type: open
  name: Stacker Accounts Records API
  slug: open-stacker-records-api
- collection_type: open
  name: Stacker API
  slug: open-stacker
common:
- group: commercial
  href: https://artifacts.apis.io/stacker/plans/stacker-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/stacker-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/stacker/rate-limits/stacker-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/stacker-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/stacker/finops/stacker-finops.yml
  title: ''
  type: FinOps
  url: finops/stacker-finops.yml
- group: agent
  href: https://artifacts.apis.io/stacker/agentic-access/stacker-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/stacker-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/stacker/security/stacker-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/stacker-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/stacker/authentication/stacker-authentication.yml
  title: ''
  type: Authentication
  url: authentication/stacker-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/stackermedia
- group: company
  title: Stacker - No-Code Platform
  type: Website
  url: https://stacker.ai/
- group: docs
  title: Stacker Documentation
  type: Documentation
  url: https://docs.stackerhq.com/
- group: start
  title: Open API Overview
  type: GettingStarted
  url: https://docs.stackerhq.com/stacker/ai-and-automations/open-api-overview
- group: auth
  title: API Authentication
  type: Authentication
  url: https://docs.stackerhq.com/stacker/ai-and-automations/open-api-overview/authentication
- group: commercial
  title: Stacker Pricing
  type: Pricing
  url: https://stacker.ai/pricing
- group: company
  title: Stacker Blog
  type: Blog
  url: https://stacker.ai/blog
- group: start
  title: Stacker App Login
  type: Login
  url: https://app.stackerhq.com/
- group: agent
  title: ''
  type: LlmsText
  url: https://api.go.stackerhq.com/llms.txt
created: '2025-01-01'
description: Stacker is a no-code platform that enables organizations to build custom business applications, internal tools, and customer portals on top of their existing data sources — including Airtable, Google Sheets, SQL databases, and Salesforce — without writing code. Its drag-and-drop interface, role-based access controls, and Open API enable teams to create data-driven portals, automate workflows, and integrate with third-party services.
examples:
- key_count: 4
  name: Stacker Create Record Example
  slug: stacker-create-record-example
- key_count: 4
  name: Stacker Search Records Example
  slug: stacker-search-records-example
finops:
- has_sources: false
  method: generated
  name: Stacker Finops
  primary_unit: request
  service_category: API
  slug: stacker-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/stacker.png
json_schemas:
- name: Stacker Record
  property_count: 1
  slug: stacker-record
- name: Stacker Search Request
  property_count: 7
  slug: stacker-search-request
json_structures:
- name: Stacker Record Structure
  property_count: 0
  slug: stacker-record-structure
jsonld:
- class_count: 10
  name: Stacker Context
  property_count: 3
  slug: stacker-context
layout: provider
modified: '2026-05-19'
name: Stacker
nav: Providers
network: true
overview: 'Stacker publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Accounts API, Hello API, Objects API, and 1 more. Tagged areas include Application Development, Low-Code, No-Code, Portal, and Workflow Automation.


  The Stacker catalog on APIs.io includes 1 JSON-LD context and 2 Spectral governance rulesets.


  Stacker''s developer surface includes authentication, documentation, getting-started guide, pricing, engineering blog, and 10 more developer resources.'
plans:
- name: Stacker Plans Pricing
  plan_count: 3
  slug: stacker-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 5
  name: Stacker Rate Limits
  slug: stacker-rate-limits
rules:
- authorship: generated
  effective_rule_count: 5
  extends: []
  name: Stacker — jsonschema rules
  rule_count: 5
  severity_counts:
    error: 0
    hint: 0
    info: 1
    warn: 4
  slug: stacker-jsonschema-spectral-rules
- authorship: unmarked
  effective_rule_count: 7
  extends: []
  name: Stacker API Rules
  rule_count: 7
  severity_counts:
    error: 3
    hint: 0
    info: 0
    warn: 4
  slug: stacker-rules
score:
  band: thin
  composite: 37.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.24
      facet: regulatory
      mean: 15.1
      score: 13.5
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 36.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.55
  coverage:
    artifact_dirs: 21
    catalog_earned: 54.3
    catalog_earned_first_party: 0.0
    catalog_gap: 60.8
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 9.8
    contract_quality: 59.1
    developer_ergonomics: 34.9
    discoverability: 73.2
    operational_transparency: 7.1
  previous_composite: 37.5
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 4
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/stacker/stacker-2026-06-20T194549.png
security:
- kind: authentication
  name: Stacker Authentication
  slug: stacker-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Stacker Domain Security
  slug: stacker-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: stacker
tags:
- Application Development
- Low-Code
- No-Code
- Portal
- Workflow Automation
website: https://stacker.ai/
---
