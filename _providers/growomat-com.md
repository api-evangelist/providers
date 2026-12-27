---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 13.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Public API for Growomat advertising platform
  name: Growomat Public API
  slug: growomat-public-api
- baseURL: https://api.growomat.com
  baseurl_source: declared
  description: 'Welcome to the **Growomat API**: the same engine that runs the Growomat app, open to your own'
  name: Growomat Public API API
  slug: growomat-public-api-api
artifact_total: 12
common:
- group: design
  href: https://artifacts.apis.io/growomat-com/rules/growomat-com-rules.yml
  title: ''
  type: Spectral
  url: rules/growomat-com-rules.yml
- group: design
  href: https://artifacts.apis.io/growomat-com/json-ld/growomat-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/growomat-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/growomat-com/vocabulary/growomat-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/growomat-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/growomat-com/conformance/growomat-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/growomat-com-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/growomat-com/plans/growomat-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/growomat-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/growomat-com/data-model/growomat-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/growomat-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/growomat-com/errors/growomat-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/growomat-com-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/growomat-com/llms/growomat-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/growomat-com-llms.txt
- group: other
  href: https://artifacts.apis.io/growomat-com/hosts/growomat-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/growomat-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/growomat-com/vendors/growomat-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/growomat-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/growomat-com/packages/growomat-com-packages.yml
  title: ''
  type: SDKs
  url: packages/growomat-com-packages.yml
- group: build
  href: https://artifacts.apis.io/growomat-com/packages/growomat-com-packages.yml
  title: ''
  type: Packages
  url: packages/growomat-com-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://growomat.com/terms
- group: operate
  title: ''
  type: Support
  url: https://growomat.com/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://growomat.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://growomat.com/pricing
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/defoAI
- group: start
  title: ''
  type: DeveloperPortal
  url: https://growomat.com/developers
- group: company
  title: ''
  type: Blog
  url: https://blog.growomat.com/
- group: docs
  title: ''
  type: APIReference
  url: https://growomat.com/docs/api/
- group: auth
  href: https://artifacts.apis.io/growomat-com/security/growomat-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/growomat-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://growomat.com/
created: '2026-11-10'
description: Growomat provides a growth manager platform for Google, Microsoft, Reddit, and Meta ads, offering enterprise‑grade campaign automation, cross‑platform analytics, and affordable pricing for businesses of all sizes. The service includes a unified dashboard, AI‑assisted optimization, and integrations via the Model Context Protocol (MCP) for developers to build custom workflows.
image: https://growomat.com/og-image.png
json_schemas:
- name: AdCreate
  property_count: 25
  slug: growomat-com-ad-create
- name: AdUpdate
  property_count: 25
  slug: growomat-com-ad-update
- name: CampaignCreate
  property_count: 22
  slug: growomat-com-campaign-create
- name: CampaignUpdate
  property_count: 22
  slug: growomat-com-campaign-update
- name: ConversionActionCreate
  property_count: 13
  slug: growomat-com-conversion-action-create
- name: SyncTriggerRequest
  property_count: 7
  slug: growomat-com-sync-trigger-request
jsonld:
- class_count: 73
  name: Growomat Com Context
  property_count: 242
  slug: growomat-com-context
layout: provider
modified: '2026-11-10'
name: Growomat
nav: Providers
network: true
overview: 'Growomat publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including Public API API, and 1 more. Tagged areas include Ads, Growth, Automation, Artificial Intelligence, and MCP.


  The Growomat catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Growomat''s developer surface includes support, pricing, engineering blog, API reference, and 18 more developer resources.'
plans:
- name: Growomat Plans Pricing
  plan_count: 3
  slug: growomat-com-plans-pricing
random_paper: 4
rules:
- authorship: generated
  effective_rule_count: 107
  extends:
  - spectral:oas
  name: Growomat API Rules
  rule_count: 66
  severity_counts:
    error: 49
    hint: 0
    info: 2
    warn: 15
  slug: growomat-com-rules
score:
  band: developing
  composite: 39.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.19
      facet: regulatory
      mean: 15.1
      score: 16.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 40.06
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.55
  coverage:
    artifact_dirs: 21
    catalog_earned: 74.8
    catalog_earned_first_party: 12.0
    catalog_gap: 40.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 60.3
    developer_ergonomics: 20.9
    discoverability: 73.2
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 39.5
  provenance:
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/growomat-com/growomat-com-2026-12-08T213437.png
security:
- kind: domain-security
  name: Growomat Domain Security
  slug: growomat-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: growomat-com
tags:
- Ads
- Growth
- Automation
- Artificial Intelligence
- MCP
website: https://growomat.com/
---
