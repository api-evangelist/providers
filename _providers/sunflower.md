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
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: hosted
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 7.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Public, read-only Model Context Protocol server (Streamable HTTP, no sign-in) that lets an AI agent check which US states Sunflower Clinic serves, get treatment pricing, quote the clinic's approved me
  name: Sunflower Clinic MCP Server
  slug: sunflower-clinic-mcp
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/sunflower/plans/sunflower-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sunflower-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/sunflower/conventions/sunflower-conventions.yml
  title: ''
  type: Conventions
  url: conventions/sunflower-conventions.yml
- group: design
  href: https://artifacts.apis.io/sunflower/conformance/sunflower-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sunflower-conformance.yml
- group: agent
  href: https://artifacts.apis.io/sunflower/llms/sunflower-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sunflower-llms.txt
- group: agent
  href: https://artifacts.apis.io/sunflower/mcp/sunflower-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/sunflower-mcp.yml
- group: other
  href: https://artifacts.apis.io/sunflower/hosts/sunflower-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/sunflower-hosts.yml
- group: other
  href: https://artifacts.apis.io/sunflower/vendors/sunflower-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/sunflower-vendors.yml
- group: auth
  href: https://artifacts.apis.io/sunflower/security/sunflower-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sunflower-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sunflowerclinic.com/
- group: start
  title: ''
  type: GettingStarted
  url: https://app.sunflowerclinic.com/
- group: start
  title: ''
  type: Login
  url: https://app.sunflowerclinic.com/portal
- group: commercial
  title: ''
  type: Pricing
  url: https://sunflowerclinic.com/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sunflowerclinic.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sunflowerclinic.com/terms-of-service
- group: commercial
  title: ''
  type: GlobalPrivacyControl
  url: https://sunflowerclinic.com/privacy-policy
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://sunflowerclinic.com/privacy-policy
created: '2026-12-23'
description: 'Sunflower (Sunflower Clinic, operated with Koby Empire, Inc. dba Sunflower Sober) is a Y Combinator-backed US telehealth clinic for alcohol and nicotine: licensed clinicians prescribe naltrexone for drinking and varenicline for quitting nicotine after an online assessment, with care-team messaging, therapist-led groups and the Sunflower app with Sam, an AI sponsor. For agents it publishes an llms.txt, a /.well-known/clinic.json facts document and a public, read-only remote MCP server.'
image: https://sunflowerclinic.com/images/logo.svg
layout: provider
mcp_servers:
- description: Remote MCP server at sunflowerclinic.com over streamable HTTP; 4 tools listed.
  name: Sunflower Clinic MCP Server
  slug: sunflower-clinic
modified: '2026-12-24'
name: Sunflower
nav: Providers
network: true
overview: 'Sunflower is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Telehealth, Addiction Treatment, and MCP.


  Sunflower''s developer surface includes getting-started guide, pricing, and 14 more developer resources.'
plans:
- name: Sunflower Plans Pricing
  plan_count: 4
  slug: sunflower-plans-pricing
random_paper: 37
rate_limits:
- limit_count: 0
  name: Sunflower Rate Limits
  slug: sunflower-rate-limits
score:
  band: emerging
  composite: 25.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.94
      facet: regulatory
      mean: 12.1
      score: 18.4
      weight: 0.15
    base: 24.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.29
  coverage:
    artifact_dirs: 12
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 75.0
    operational_transparency: 0.0
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Health
    regime_id: health
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Sunflower Domain Security
  slug: sunflower-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: sunflower
tags:
- Company
- Healthcare
- Telehealth
- Addiction Treatment
- MCP
- Digital Health
website: https://sunflowerclinic.com/
---
