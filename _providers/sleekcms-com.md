---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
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
  score: 29.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Developer API for managing content, sites, and AI features. Documentation is at the developer portal and describes endpoints for content CRUD, site publishing, and AI assistance.
  name: SleekCMS API
  slug: sleekcms-api
- baseURL: https://app.sleekcms.com
  baseurl_source: declared
  description: 'SleekCMS API as documented publicly: 3 operations. Contract generated from the documentation by API Evangelist (2026-11-25); not the provider''s own document.'
  name: SleekCMS API
  slug: sleekcms-com-api
artifact_total: 7
common:
- group: other
  href: https://artifacts.apis.io/sleekcms-com/capabilities/sleekcms-com-capability-edges.yml
  title: SleekCMS Business Capability Map
  type: CapabilityMap
  url: capabilities/sleekcms-com-capability-edges.yml
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.sleeksite.ai/getting-started
- group: commercial
  href: https://artifacts.apis.io/sleekcms-com/plans/sleekcms-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sleekcms-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/sleekcms-com/rules/sleekcms-com-rules.yml
  title: ''
  type: Spectral
  url: rules/sleekcms-com-rules.yml
- group: design
  href: https://artifacts.apis.io/sleekcms-com/json-ld/sleekcms-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/sleekcms-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/sleekcms-com/vocabulary/sleekcms-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/sleekcms-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/sleekcms-com/data-model/sleekcms-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/sleekcms-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/sleekcms-com/conformance/sleekcms-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sleekcms-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/sleekcms-com/well-known/sleekcms-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sleekcms-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/sleekcms-com/hosts/sleekcms-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sleekcms-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/sleekcms-com/vendors/sleekcms-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sleekcms-com-vendors.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.sleekcms.com/solutions/developers
- group: auth
  href: https://artifacts.apis.io/sleekcms-com/security/sleekcms-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sleekcms-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.sleekcms.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.sleekcms.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.sleekcms.com/
- group: company
  title: ''
  type: Blog
  url: https://www.sleekcms.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.sleekcms.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.sleekcms.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sleekcms.com/privacy
created: '2026-11-24'
description: SleekCMS provides an AI‑powered website builder, static site generator, and headless CMS platform. It offers tools for developers, agencies, and small businesses to create, edit, and host websites with built‑in AI assistants, booking forms, SEO metadata, and live preview. The service includes a sync feature for local development, cloud hosting with CDN, and a REST API for content management and integrations.
image: https://img.sleekcms.com/2z11f/mof8suw2.png?w=1200&h=630
json_schemas:
- name: GetSiteLatestResponse
  property_count: 4
  slug: sleekcms-com-get-site-latest-response
jsonld:
- class_count: 1
  name: Sleekcms Com Context
  property_count: 4
  slug: sleekcms-com-context
layout: provider
modified: '2026-11-24'
name: SleekCMS
nav: Providers
network: true
overview: 'SleekCMS is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Website Builder, CMS, Developers, and Agencies.


  The SleekCMS catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  SleekCMS''s developer surface includes getting-started guide, documentation, API reference, engineering blog, pricing, and 15 more developer resources.'
plans:
- name: SleekCMS Plans Pricing
  plan_count: 2
  slug: sleekcms-com-plans-pricing
random_paper: 19
rules:
- authorship: generated
  effective_rule_count: 81
  extends:
  - spectral:oas
  name: SleekCMS API Rules
  rule_count: 40
  severity_counts:
    error: 38
    hint: 0
    info: 1
    warn: 1
  slug: sleekcms-com-rules
score:
  band: thin
  composite: 30.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.34
      facet: regulatory
      mean: 15.1
      score: 17.4
      weight: 0.15
    base: 30.07
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 30.42
  coverage:
    artifact_dirs: 19
    catalog_earned: 56.2
    catalog_earned_first_party: 8.0
    catalog_gap: 58.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 22.0
    contract_quality: 21.2
    developer_ergonomics: 39.5
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 30.4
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
    score: 17.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: SleekCMS Domain Security
  slug: sleekcms-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: sleekcms-com
tags:
- Artificial Intelligence
- Website Builder
- CMS
- Developers
- Agencies
- Small Business
website: https://www.sleekcms.com/
---
