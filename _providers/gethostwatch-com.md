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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.4
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: API for Hostwatch infrastructure control plane
  name: Hostwatch API
  slug: hostwatch-api
- description: 'Hostwatch API as documented publicly: 2 operations. Contract generated from the documentation by API Evangelist (2026-11-10); not the provider''s own document.'
  name: Hostwatch API
  slug: gethostwatch-com-api
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/gethostwatch-com/plans/gethostwatch-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/gethostwatch-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/gethostwatch-com/rules/gethostwatch-com-rules.yml
  title: ''
  type: Spectral
  url: rules/gethostwatch-com-rules.yml
- group: design
  href: https://artifacts.apis.io/gethostwatch-com/json-ld/gethostwatch-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/gethostwatch-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/gethostwatch-com/vocabulary/gethostwatch-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/gethostwatch-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/gethostwatch-com/data-model/gethostwatch-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/gethostwatch-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/gethostwatch-com/conformance/gethostwatch-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/gethostwatch-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/gethostwatch-com/well-known/gethostwatch-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/gethostwatch-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/gethostwatch-com/hosts/gethostwatch-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gethostwatch-com-hosts.yml
- group: auth
  title: ''
  type: Security
  url: https://gethostwatch.com/compute/security/
- group: start
  title: ''
  type: Login
  url: https://gethostwatch.com/signin/
- group: start
  title: ''
  type: GettingStarted
  url: https://gethostwatch.com/guide/getting-started/
- group: auth
  href: https://artifacts.apis.io/gethostwatch-com/security/gethostwatch-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gethostwatch-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gethostwatch.com/
- group: docs
  title: ''
  type: Documentation
  url: https://gethostwatch.com/guide/
- group: other
  title: ''
  type: Product
  url: https://gethostwatch.com/product/
- group: other
  title: ''
  type: MobileApp
  url: https://gethostwatch.com/mobile-app/
- group: other
  title: ''
  type: Deployments
  url: https://gethostwatch.com/deployments/
- group: other
  title: ''
  type: Modules
  url: https://gethostwatch.com/modules/
- group: other
  title: ''
  type: Protection
  url: https://gethostwatch.com/protection/
- group: other
  title: ''
  type: Compute
  url: https://gethostwatch.com/compute/
- group: company
  title: ''
  type: Blog
  url: https://gethostwatch.com/blog/
- group: company
  title: ''
  type: About
  url: https://gethostwatch.com/about/
- group: operate
  title: ''
  type: Support
  url: https://gethostwatch.com/support/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://gethostwatch.com/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://gethostwatch.com/terms/
- group: other
  title: ''
  type: Sitemap
  url: https://gethostwatch.com/sitemap.xml
coverage:
  checked: '2026-11-10'
  detail: The provider's documentation is public HTML but does not publish any machine‑readable OpenAPI, GraphQL, AsyncAPI or other contract.
  evidence:
  - status: 200
    url: https://gethostwatch.com/guide/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-09'
description: Hostwatch provides an infrastructure control plane that observes servers, detects HTTP attacks, and applies scoped mitigations. Built by Sergii Ziborov, it offers both cloud and private enterprise deployments with subscription and trial options, integrating native iPhone/iPad clients and a web console for comprehensive monitoring and response.
image: https://gethostwatch.com/visuals/hostwatch-signal-core.png
json_schemas:
- name: PostRequest
  property_count: 2
  slug: gethostwatch-com-post-request
jsonld:
- class_count: 1
  name: Gethostwatch Com Context
  property_count: 2
  slug: gethostwatch-com-context
layout: provider
modified: '2026-11-09'
name: Hostwatch
nav: Providers
network: true
overview: 'Hostwatch is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Infrastructure, Monitoring, Security, Cloud, and Private Enterprise.


  The Hostwatch catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  Hostwatch''s developer surface includes getting-started guide, documentation, engineering blog, support, and 22 more developer resources.'
plans:
- name: Hostwatch Plans Pricing
  plan_count: 4
  slug: gethostwatch-com-plans-pricing
random_paper: 25
rules:
- authorship: generated
  effective_rule_count: 67
  extends:
  - spectral:oas
  name: Hostwatch API Rules
  rule_count: 26
  severity_counts:
    error: 24
    hint: 0
    info: 1
    warn: 1
  slug: gethostwatch-com-rules
score:
  band: thin
  composite: 31.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.38
      facet: regulatory
      mean: 15.1
      score: 24.3
      weight: 0.15
    base: 30.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.79
  coverage:
    artifact_dirs: 19
    catalog_earned: 60.2
    catalog_earned_first_party: 12.0
    catalog_gap: 54.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 22.0
    contract_quality: 18.4
    developer_ergonomics: 27.9
    discoverability: 57.1
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 31.8
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/gethostwatch-com/gethostwatch-com-2026-12-08T212100.png
security:
- kind: domain-security
  name: Hostwatch Domain Security
  slug: gethostwatch-com-domain-security
  summary_line: TLSv1.3 · HSTS
slug: gethostwatch-com
tags:
- Infrastructure
- Monitoring
- Security
- Cloud
- Private Enterprise
website: https://gethostwatch.com/
---
