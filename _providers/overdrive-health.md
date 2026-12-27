---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/overdrive-health/llms/overdrive-health-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/overdrive-health-llms.txt
- group: other
  href: https://artifacts.apis.io/overdrive-health/hosts/overdrive-health-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/overdrive-health-hosts.yml
- group: build
  href: https://artifacts.apis.io/overdrive-health/integrations/overdrive-health-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/overdrive-health-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/overdrive-health/vendors/overdrive-health-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/overdrive-health-vendors.yml
- group: auth
  href: https://artifacts.apis.io/overdrive-health/security/overdrive-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/overdrive-health-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.overdrive.health/
- group: company
  title: ''
  type: About
  url: https://www.overdrive.health/about
- group: operate
  title: ''
  type: Contact
  url: https://www.overdrive.health/contact
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.overdrive.health/privacy-policy
- group: start
  title: ''
  type: Login
  url: https://app.overdrive.health/
coverage:
  checked: '2026-12-23'
  detail: Overdrive Health sells outsourced medical billing services; its site, sitemap and llms.txt list only marketing pages and a demo booking link, app.overdrive.health is a login-only customer SPA, and no API docs, spec, MCP or developer host exist (docs.overdrive.health and developers.overdrive.health do not resolve).
  evidence:
  - status: 200
    url: https://www.overdrive.health/llms.txt
  - status: 200
    url: https://www.overdrive.health/sitemap.xml
  - status: 404
    url: https://www.overdrive.health/docs
  - status: 200
    url: https://app.overdrive.health/
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: 'Overdrive Health, Inc. is a Y Combinator-backed (Winter 2026) company offering AI-powered, human-led outsourced medical billing and revenue cycle management services, starting with ambulance/EMS billing: insurance discovery, eligibility verification, clinical documentation QA, automated coding, patient invoicing and collections, and denials and appeals. It operates a customer web application but publishes no public API, developer documentation or machine-readable contract.'
image: https://www.overdrive.health/logo-icon.svg
layout: provider
modified: '2026-12-23'
name: Overdrive Health
nav: Providers
network: true
overview: Overdrive Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Medical Billing, Revenue Cycle Management, and Insurance Eligibility.
plans:
- name: Overdrive Health Plans Pricing
  plan_count: 0
  slug: overdrive-health-plans-pricing
random_paper: 17
rate_limits:
- limit_count: 0
  name: Overdrive Health Rate Limits
  slug: overdrive-health-rate-limits
score:
  band: minimal
  composite: 8.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.96
      facet: regulatory
      mean: 12.1
      score: 5.7
      weight: 0.15
    base: 9.36
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.4
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 5.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Overdrive Health Domain Security
  slug: overdrive-health-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: overdrive-health
tags:
- Company
- Healthcare
- Medical Billing
- Revenue Cycle Management
- Insurance Eligibility
- EMS
- Y Combinator
website: https://www.overdrive.health/
---
