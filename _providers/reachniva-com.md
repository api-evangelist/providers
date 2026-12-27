---
access_model:
  confidence: low
  label: Paid · Requires approval
  onboarding: approval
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
    auth_clarity: bearer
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
    operation_distinctiveness: distinct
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
  score: 16.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://reachniva.com
  baseurl_source: declared
  description: ReachNiva API as documented publicly. Contract generated from the documentation by API Evangelist (2026-12-21); not the provider's own document.
  name: ReachNiva API
  slug: reachniva-com-api
artifact_total: 8
common:
- group: commercial
  href: https://artifacts.apis.io/reachniva-com/plans/reachniva-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/reachniva-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/reachniva-com/rules/reachniva-com-rules.yml
  title: ''
  type: Spectral
  url: rules/reachniva-com-rules.yml
- group: design
  href: https://artifacts.apis.io/reachniva-com/json-ld/reachniva-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/reachniva-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/reachniva-com/vocabulary/reachniva-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/reachniva-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/reachniva-com/data-model/reachniva-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/reachniva-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/reachniva-com/conformance/reachniva-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/reachniva-com-conformance.yml
- group: other
  href: https://artifacts.apis.io/reachniva-com/hosts/reachniva-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/reachniva-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/reachniva-com/vendors/reachniva-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/reachniva-com-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.reachniva.com/trust
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.reachniva.com/legal/terms
- group: operate
  title: ''
  type: Support
  url: https://www.reachniva.com/help
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.reachniva.com/legal/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.reachniva.com/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://www.reachniva.com/media/reachniva-demo.mp4?v=9c30e57d
- group: auth
  href: https://artifacts.apis.io/reachniva-com/security/reachniva-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/reachniva-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.reachniva.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.reachniva.com/marketplace-api
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: 200
    url: https://www.reachniva.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-21'
description: ReachNiva provides a B2B buyer discovery and outreach platform that helps sellers find and engage potential buyers. The service offers a Marketplace Outreach API allowing partners to integrate catalog submission, launch outreach campaigns, and track progress through a set of REST endpoints. Documentation includes detailed OpenAPI specifications, usage guides, pricing information, and legal terms. ReachNiva aims to streamline sales workflows by automating buyer matching, email outreach, and meeting scheduling, supporting both managed and self‑service outreach plans.
image: https://reachniva.com/atlas/v1/reachniva-atlas-share.jpg
json_schemas:
- name: PostApiMarketplacePartnerLaunchesRequest
  property_count: 12
  slug: reachniva-com-post-api-marketplace-partner-launches-request
- name: PostApiMarketplacePartnerPlansRequest
  property_count: 4
  slug: reachniva-com-post-api-marketplace-partner-plans-request
- name: PostApiMarketplacePartnerPlansResponse
  property_count: 4
  slug: reachniva-com-post-api-marketplace-partner-plans-response
jsonld:
- class_count: 3
  name: Reachniva Com Context
  property_count: 16
  slug: reachniva-com-context
layout: provider
modified: '2026-12-21'
name: ReachNiva
nav: Providers
network: true
overview: 'ReachNiva is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Marketplace, Buyer Discovery, B2B Sales, Industrial Supply, and Trade Finance.


  The ReachNiva catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ReachNiva''s developer surface includes support, pricing, documentation, and 14 more developer resources.'
plans:
- name: ReachNiva Plans Pricing
  plan_count: 5
  slug: reachniva-com-plans-pricing
random_paper: 29
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: ReachNiva API Rules
  rule_count: 43
  severity_counts:
    error: 41
    hint: 0
    info: 1
    warn: 1
  slug: reachniva-com-rules
score:
  band: thin
  composite: 30.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.57
      facet: regulatory
      mean: 15.1
      score: 18.9
      weight: 0.15
    base: 30.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.81
  coverage:
    artifact_dirs: 17
    catalog_earned: 71.8
    catalog_earned_first_party: 12.0
    catalog_gap: 43.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 57.4
    contract_governance: 22.0
    contract_quality: 26.1
    developer_ergonomics: 14.0
    discoverability: 67.9
    operational_transparency: 0.0
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: ReachNiva Domain Security
  slug: reachniva-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: reachniva-com
tags:
- Marketplace
- Buyer Discovery
- B2B Sales
- Industrial Supply
- Trade Finance
- Partner Programs
- Mobile App
website: https://www.reachniva.com/
---
