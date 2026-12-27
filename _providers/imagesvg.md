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
    mcp_server: documented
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
  score: 30.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'ImageSVG MCP for ChatGPT: an OAuth-protected, Streamable HTTP MCP endpoint at https://imagesvg.com/mcp; the supported workflow opens a panel in ChatGPT. There is no separate REST conversion endpoint o'
  name: ImageSVG MCP for ChatGPT
  slug: imagesvg-api
artifact_total: 7
common:
- group: commercial
  href: https://artifacts.apis.io/imagesvg/plans/imagesvg-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/imagesvg-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/imagesvg/rules/imagesvg-rules.yml
  title: ''
  type: Spectral
  url: rules/imagesvg-rules.yml
- group: design
  href: https://artifacts.apis.io/imagesvg/json-ld/imagesvg-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/imagesvg-context.jsonld
- group: design
  href: https://artifacts.apis.io/imagesvg/vocabulary/imagesvg-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/imagesvg-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/imagesvg/data-model/imagesvg-data-model.yml
  title: ''
  type: DataModel
  url: data-model/imagesvg-data-model.yml
- group: design
  href: https://artifacts.apis.io/imagesvg/conformance/imagesvg-conformance.yml
  title: ''
  type: Conformance
  url: conformance/imagesvg-conformance.yml
- group: agent
  href: https://artifacts.apis.io/imagesvg/llms/imagesvg-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/imagesvg-llms.txt
- group: agent
  href: https://artifacts.apis.io/imagesvg/mcp/imagesvg-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/imagesvg-mcp.yml
- group: agent
  href: https://artifacts.apis.io/imagesvg/well-known/imagesvg-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/imagesvg-well-known.yml
- group: other
  href: https://artifacts.apis.io/imagesvg/hosts/imagesvg-hosts.yml
  title: ''
  type: Hosts
  url: hosts/imagesvg-hosts.yml
- group: other
  href: https://artifacts.apis.io/imagesvg/vendors/imagesvg-vendors.yml
  title: ''
  type: Vendors
  url: vendors/imagesvg-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://imagesvg.com/en/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://imagesvg.com/en/privacy
- group: auth
  href: https://artifacts.apis.io/imagesvg/security/imagesvg-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/imagesvg-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://imagesvg.com/en/
- group: docs
  title: ''
  type: Documentation
  url: https://imagesvg.com/en/developers
- group: commercial
  title: ''
  type: Pricing
  url: https://imagesvg.com/en/pricing
- group: company
  title: ''
  type: Blog
  url: https://imagesvg.com/en/blog
- group: operate
  title: ''
  type: Support
  url: https://imagesvg.com/en/contact
coverage:
  checked: '2026-11-10'
  detail: MCP endpoint requires OAuth authentication, returning 401 Unauthorized.
  evidence:
  - status: 401
    url: https://imagesvg.com/mcp
  reason: auth-required
  state: gated
created: '2026-11-10'
description: ImageSVG provides a free online tool that converts raster images such as PNG, JPG, WebP, GIF, and BMP into scalable vector SVG files. Users can also export results as PDF, EPS, or DXF formats. The service offers a limited number of free conversions per month and paid plans for higher usage, targeting designers, developers, and anyone needing scalable graphics without installing software.
image: https://imagesvg.com/social-preview.png
json_schemas:
- name: GetMcpResponse
  property_count: 1
  slug: imagesvg-get-mcp-response
jsonld:
- class_count: 1
  name: Imagesvg Context
  property_count: 0
  slug: imagesvg-context
layout: provider
mcp_servers:
- description: Remote MCP server at imagesvg.com requiring OAuth.
  name: ImageSVG MCP Server
  slug: imagesvg-mcp-yml
modified: '2026-11-10'
name: ImageSVG
nav: Providers
network: true
overview: 'ImageSVG is listed with 1 API on the [APIs.io](https://apis.io/) network: MCP for ChatGPT. Tagged areas include Image Conversion, Vector Graphics, Paid Plans, and Design.


  The ImageSVG catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  ImageSVG''s developer surface includes documentation, pricing, engineering blog, support, and 15 more developer resources.'
plans:
- name: ImageSVG Plans Pricing
  plan_count: 3
  slug: imagesvg-plans-pricing
random_paper: 11
rules:
- authorship: generated
  effective_rule_count: 69
  extends:
  - spectral:oas
  name: ImageSVG API Rules
  rule_count: 28
  severity_counts:
    error: 26
    hint: 0
    info: 1
    warn: 1
  slug: imagesvg-rules
score:
  band: thin
  composite: 27.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 26.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.56
  coverage:
    artifact_dirs: 20
    catalog_earned: 55.2
    catalog_earned_first_party: 12.0
    catalog_gap: 59.9
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 22.0
    contract_quality: 19.6
    developer_ergonomics: 16.3
    discoverability: 58.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 27.6
  provenance:
    conformance: derived
    contracts:
      callable: 0.0
      derived: 1
      marker_coverage: 100.0
      total: 1
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/imagesvg/imagesvg-2026-12-08T220049.png
security:
- kind: domain-security
  name: ImageSVG Domain Security
  slug: imagesvg-domain-security
  summary_line: TLSv1.3 · HSTS
slug: imagesvg
tags:
- Image Conversion
- Vector Graphics
- Paid Plans
- Design
website: https://imagesvg.com/en/
---
