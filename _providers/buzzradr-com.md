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
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
    mcp_server: documented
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
    rate_limit_signal: verified
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Anonymous read-only public trend API for BuzzRadr.
  name: BuzzRadr Public HOT API
  slug: buzzradr-public-hot-api
- baseURL: https://buzzradr.com
  baseurl_source: declared
  conformant_ops: 4
  description: Anonymous read-only public trend API for BuzzRadr. No API key, no signup. Responses are CDN-cached for 1-5 minutes depending on the endpoint; abusive traffic may receive 429 with a retry-after header.
  name: BuzzRadr Public HOT API API
  slug: buzzradr-public-hot-api-api
artifact_total: 9
common:
- group: design
  href: https://artifacts.apis.io/buzzradr-com/rules/buzzradr-com-rules.yml
  title: ''
  type: Spectral
  url: rules/buzzradr-com-rules.yml
- group: design
  href: https://artifacts.apis.io/buzzradr-com/json-ld/buzzradr-com-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/buzzradr-com-context.jsonld
- group: design
  href: https://artifacts.apis.io/buzzradr-com/vocabulary/buzzradr-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/buzzradr-com-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/buzzradr-com/conformance/buzzradr-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/buzzradr-com-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/buzzradr-com/plans/buzzradr-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/buzzradr-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/buzzradr-com/data-model/buzzradr-com-data-model.yml
  title: ''
  type: DataModel
  url: data-model/buzzradr-com-data-model.yml
- group: design
  href: https://artifacts.apis.io/buzzradr-com/errors/buzzradr-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/buzzradr-com-problem-types.yml
- group: agent
  href: https://artifacts.apis.io/buzzradr-com/mcp/buzzradr-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/buzzradr-com-mcp.yml
- group: other
  href: https://artifacts.apis.io/buzzradr-com/hosts/buzzradr-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/buzzradr-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/buzzradr-com/vendors/buzzradr-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/buzzradr-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://buzzradr.com/terms-of-service
- group: operate
  title: ''
  type: StatusPage
  url: https://buzzradr.com/status
- group: auth
  title: ''
  type: Security
  url: https://buzzradr.com/settings/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://buzzradr.com/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://buzzradr.com/pricing
- group: start
  title: ''
  type: Login
  url: https://buzzradr.com/sign-in
- group: docs
  title: ''
  type: Documentation
  url: https://buzzradr.com/docs
- group: company
  title: ''
  type: Blog
  url: https://buzzradr.com/blog
- group: auth
  href: https://artifacts.apis.io/buzzradr-com/security/buzzradr-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/buzzradr-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://buzzradr.com/
- group: commercial
  href: https://artifacts.apis.io/buzzradr-com/terms/buzzradr-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/buzzradr-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/buzzradr-com/privacy/buzzradr-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/buzzradr-com-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/buzzradr-com/data-license/buzzradr-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/buzzradr-com-data-license.yml
created: '2026-11-03'
description: BuzzRadr provides a platform that aggregates public trend channels, keyword radars, and team briefs, enabling content teams to discover, monitor, and share important market trends. The service turns market heat into actionable topic signals, helping organizations stay ahead of emerging topics and make data‑driven decisions. It offers customizable dashboards, alerts, and collaborative tools for efficient trend analysis across industries.
image: https://buzzradr.com/preview.png
json_schemas:
- name: PublicSource
  property_count: 9
  slug: buzzradr-com-public-source
- name: PublicTopic
  property_count: 22
  slug: buzzradr-com-public-topic
jsonld:
- class_count: 4
  name: Buzzradr Com Context
  property_count: 43
  slug: buzzradr-com-context
layout: provider
mcp_servers:
- description: Remote MCP server at buzzradr.com.
  name: BuzzRadr MCP Server
  slug: buzzradr-com-mcp-yml
modified: '2026-11-03'
name: BuzzRadr
nav: Providers
network: true
overview: 'BuzzRadr publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs, including Public HOT API API, and 1 more. Tagged areas include Company, Trend Monitoring, Content Analytics, Market Intelligence, and Artificial Intelligence.


  The BuzzRadr catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  BuzzRadr''s developer surface includes pricing, documentation, engineering blog, and 20 more developer resources.'
plans:
- name: BuzzRadr Plans Pricing
  plan_count: 3
  slug: buzzradr-com-plans-pricing
random_paper: 8
rules:
- authorship: generated
  effective_rule_count: 78
  extends:
  - spectral:oas
  name: BuzzRadr API Rules
  rule_count: 37
  severity_counts:
    error: 35
    hint: 0
    info: 1
    warn: 1
  slug: buzzradr-com-rules
score:
  band: thin
  composite: 37.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.16
      facet: regulatory
      mean: 15.1
      score: 14.0
      weight: 0.15
    base: 37.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 37.26
  coverage:
    artifact_dirs: 21
    catalog_earned: 71.8
    catalog_earned_first_party: 12.0
    catalog_gap: 43.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 59.6
    contract_governance: 22.0
    contract_quality: 53.3
    developer_ergonomics: 5.8
    discoverability: 68.3
    operational_transparency: 11.9
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 37.3
  provenance:
    conformance: derived
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: domain-security
  name: BuzzRadr Domain Security
  slug: buzzradr-com-domain-security
  summary_line: TLSv1.3
slug: buzzradr-com
tags:
- Company
- Trend Monitoring
- Content Analytics
- Market Intelligence
- Artificial Intelligence
website: https://buzzradr.com/
---
