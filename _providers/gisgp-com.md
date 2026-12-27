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
  band: agent-aware
  dimensions:
    agent_card: flavored
    agent_skills: false
    agentic_access: derived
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
  score: 17.6
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 3
  human_in_the_loop: 0
  name: GISGP Agentic Access
  operation_count: 5
  slug: gisgp-com-agentic-access
  summary_line: 5 operations · 3 acting
api_count: 1
apis:
- baseURL: https://gisgp.com
  baseurl_source: declared
  description: The Convert API from GISGP — 4 operation(s) for convert.
  name: GISGP Convert API
  slug: gisgp-com-convert-api
- baseURL: https://gisgp.com
  baseurl_source: declared
  description: The Tools API from GISGP — 1 operation(s) for tools.
  name: GISGP Tools API
  slug: gisgp-com-tools-api
artifact_total: 6
common:
- group: agent
  href: https://artifacts.apis.io/gisgp-com/agentic-access/gisgp-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/gisgp-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/gisgp-com/plans/gisgp-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/gisgp-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/gisgp-com/rules/gisgp-com-rules.yml
  title: ''
  type: Spectral
  url: rules/gisgp-com-rules.yml
- group: design
  href: https://artifacts.apis.io/gisgp-com/conformance/gisgp-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/gisgp-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/gisgp-com/llms/gisgp-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gisgp-com-llms.txt
- group: other
  href: https://artifacts.apis.io/gisgp-com/a2a/gisgp-com-a2a.yml
  title: ''
  type: AgentCard
  url: a2a/gisgp-com-a2a.yml
- group: other
  href: https://artifacts.apis.io/gisgp-com/hosts/gisgp-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gisgp-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/gisgp-com/vendors/gisgp-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/gisgp-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://gisgp.com/terms
- group: operate
  title: ''
  type: Support
  url: https://gisgp.com/help
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://gisgp.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://gisgp.com/pricing
- group: start
  title: ''
  type: Login
  url: https://gisgp.com/login
- group: docs
  title: ''
  type: Documentation
  url: https://gisgp.com/docs/agent-cookbook
- group: company
  title: ''
  type: Blog
  url: https://gisgp.com/blog/mcp-traffic-counter-two-bugs
- group: docs
  title: ''
  type: APIReference
  url: https://gisgp.com/llms.txt
- group: auth
  href: https://artifacts.apis.io/gisgp-com/security/gisgp-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gisgp-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gisgp.com/
created: '2026-11-10'
description: GISGP provides free online GIS file conversion tools, allowing users to convert between formats such as KML, SHP, GeoJSON, DXF, GPX, CSV, and more. The service offers coordinate conversions (lat/long to UTM, MGRS) and integrates with ArcGIS Online for data import/export, all without requiring sign‑up for files up to 10 MB. It targets developers and GIS professionals needing quick, web‑based format transformations.
image: https://gisgp.com/landing/og-image.png
layout: provider
modified: '2026-11-10'
name: GISGP
nav: Providers
network: true
overview: 'GISGP publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 2 APIs: Convert API and Tools API. Tagged areas include GIS, Conversion, GeoJSON, and ArcGIS.


  The GISGP catalog on APIs.io includes 1 Spectral governance ruleset.


  GISGP''s developer surface includes support, pricing, documentation, engineering blog, API reference, and 13 more developer resources.'
plans:
- name: GISGP Plans Pricing
  plan_count: 11
  slug: gisgp-com-plans-pricing
random_paper: 22
rules:
- authorship: generated
  effective_rule_count: 77
  extends:
  - spectral:oas
  name: GISGP API Rules
  rule_count: 36
  severity_counts:
    error: 34
    hint: 0
    info: 1
    warn: 1
  slug: gisgp-com-rules
score:
  band: thin
  composite: 36.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 37.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.79
  coverage:
    artifact_dirs: 17
    catalog_earned: 48.5
    catalog_earned_first_party: 12.0
    catalog_gap: 66.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 48.0
    developer_ergonomics: 23.3
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 36.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: GISGP Domain Security
  slug: gisgp-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: gisgp-com
tags:
- GIS
- Conversion
- GeoJSON
- ArcGIS
website: https://gisgp.com/
---
