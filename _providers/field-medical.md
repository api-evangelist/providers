---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - rate-limits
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
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: platform
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 23.9
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'An anonymous, read-oriented Model Context Protocol endpoint served from Field Medical''s own corporate domain. It is provided by the Wix website platform (Wix Site MCP), not authored by Field Medical, '
  name: Field Medical Site MCP
  slug: field-medical-site-mcp
artifact_total: 6
common:
- group: auth
  href: https://artifacts.apis.io/field-medical/security/field-medical-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/field-medical-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.fieldmedicalinc.com/
- group: company
  title: ''
  type: Blog
  url: https://www.fieldmedicalinc.com/news
- group: company
  title: ''
  type: BlogRSS
  url: https://www.fieldmedicalinc.com/blog-feed.xml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/field-medical/
- group: company
  title: ''
  type: Careers
  url: https://www.fieldmedicalinc.com/careers
- group: company
  title: ''
  type: Investors
  url: https://www.fieldmedicalinc.com/investors
- group: agent
  href: https://artifacts.apis.io/field-medical/mcp/field-medical-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/field-medical-mcp.yml
- group: agent
  href: https://artifacts.apis.io/field-medical/llms/field-medical-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/field-medical-llms.txt
- group: auth
  href: https://artifacts.apis.io/field-medical/authentication/field-medical-authentication.yml
  title: ''
  type: Authentication
  url: authentication/field-medical-authentication.yml
- group: design
  href: https://artifacts.apis.io/field-medical/conformance/field-medical-conformance.yml
  title: ''
  type: Conformance
  url: conformance/field-medical-conformance.yml
- group: operate
  href: https://artifacts.apis.io/field-medical/rate-limits/field-medical-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/field-medical-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/field-medical/plans/field-medical-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/field-medical-plans-pricing.yml
created: '2026-08-12'
description: 'Field Medical, Inc. is a Carlsbad, California clinical-stage cardiac electrophysiology company founded in 2022 by Dr. Steven Mickelsen to build a second-generation pulsed field ablation (PFA) platform. Its FieldForce Ablation System pairs a focal catheter design with proprietary FieldBending energy and is positioned as the first PFA system purpose-built for ventricular arrhythmia ablation, with atrial fibrillation applications in development. The company holds FDA Breakthrough Device Designation and a place in the FDA TAP Pilot Program for its VT indication, has published first-in-human VCAS data in Circulation, and has raised roughly $75M across Series A and Series B. Field Medical is a medical device manufacturer, not a software vendor: it publishes no developer portal, no public REST/GraphQL API and no SDKs. Its only machine-readable public surface is the llms.txt and anonymous site MCP endpoint that its Wix-hosted corporate website serves.'
image: https://static.wixstatic.com/media/8a66b7_1cc006a6bfe247ada2ee91171488f369%7Emv2.png/v1/fill/w_192%2Ch_192%2Clg_1%2Cusm_0.66_1.00_0.01/8a66b7_1cc006a6bfe247ada2ee91171488f369%7Emv2.png
layout: provider
mcp_servers:
- description: Remote MCP server at www.fieldmedicalinc.com over HTTP; 9 tools listed.
  name: Field Medical MCP Server
  slug: field-medical-site-mcp
modified: '2026-08-12'
name: Field Medical
nav: Providers
network: true
overview: 'Field Medical is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Medical Devices, Healthcare, Cardiology, and Medical Technology.


  Field Medical''s developer surface includes engineering blog, authentication, and 11 more developer resources.'
plans:
- name: Field Medical Plans Pricing
  plan_count: 0
  slug: field-medical-plans-pricing
random_paper: 0
rate_limits:
- limit_count: 0
  name: Field Medical Rate Limits
  slug: field-medical-rate-limits
score:
  band: emerging
  composite: 14.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.18
      facet: regulatory
      mean: 12.1
      score: 10.9
      weight: 0.15
    base: 14.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.16
  coverage:
    artifact_dirs: 13
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 75.0
    operational_transparency: 0.0
  previous_composite: 14.2
  provenance:
    conformance: first-party
    mcp: platform-generated
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 10.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/field-medical/field-medical-2026-09-02T145507.png
security:
- kind: authentication
  name: Field Medical Authentication
  slug: field-medical-authentication
  summary_line: none/bearer-visitor-token · 2 schemes
- kind: domain-security
  name: Field Medical Domain Security
  slug: field-medical-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
slug: field-medical
tags:
- Company
- Medical Devices
- Healthcare
- Cardiology
- Medical Technology
- Clinical Research
- MCP
website: https://www.fieldmedicalinc.com/
---
