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
artifact_total: 4
common:
- group: auth
  title: ''
  type: Compliance
  url: https://security.aren.com/
- group: auth
  href: https://artifacts.apis.io/aren-com/security/aren-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/aren-com-trust-center.yml
- group: design
  href: https://artifacts.apis.io/aren-com/conformance/aren-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/aren-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/aren-com/llms/aren-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aren-com-llms.txt
- group: other
  href: https://artifacts.apis.io/aren-com/hosts/aren-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/aren-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/aren-com/integrations/aren-com-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/aren-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/aren-com/vendors/aren-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/aren-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/aren-com/security/aren-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aren-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.aren.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.aren.com/privacy-notice
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.aren.com/terms-of-service
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/aren-by-kabilah
- group: company
  title: ''
  type: Twitter
  url: https://x.com/aren_hq_
coverage:
  checked: '2026-12-09'
  detail: Aren sells a nursing app to health systems via "Book a demo"; its only machine surfaces are the login-gated customer dashboard (console.aren.com) and status app (status.aren.com), api.aren.com answers 404 at its root, and no docs, spec, SDK or MCP server is published anywhere on aren.com.
  evidence:
  - status: 200
    url: https://www.aren.com/
  - status: 404
    url: https://api.aren.com/
  - status: 200
    url: https://console.aren.com/
  - status: 200
    url: https://status.aren.com/
  - status: 200
    url: https://www.aren.com/llms.txt
  reason: no-developer-program
  state: none
created: '2026-12-09'
description: Aren (formerly Kabilah) is a HIPAA and SOC 2 Type II compliant agentic AI platform for nurses. It structures verbal handoffs across transitions of care, replaces paper report sheets with digital ones, guides task management, and exports report sheets to EHR note types and flowsheets. Aren integrates with Epic (listed in Epic Showroom Connection Hub) and MEDITECH over FHIR as a client; it publishes no public developer API, SDK or MCP server.
image: https://cdn.sanity.io/images/2vlv6q0q/production/ff68a0c2c319f1ca3f78a86f6e13e3e647b8eee3-1200x630.gif
layout: provider
modified: '2026-12-09'
name: Aren
nav: Providers
network: true
overview: Aren is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Nursing, Artificial Intelligence, and Clinical Documentation.
plans:
- name: Aren Plans Pricing
  plan_count: 0
  slug: aren-com-plans-pricing
random_paper: 26
rate_limits:
- limit_count: 0
  name: Aren Rate Limits
  slug: aren-com-rate-limits
score:
  band: emerging
  composite: 15.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.31
      facet: regulatory
      mean: 12.1
      score: 20.8
      weight: 0.15
    base: 13.68
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.99
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 15.0
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Health
    regime_id: health
    score: 20.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Aren Domain Security
  slug: aren-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Aren Trust Center
  slug: aren-com-trust-center
  summary_line: HIPAA, SOC 2 Type II
slug: aren-com
tags:
- Company
- Healthcare
- Nursing
- Artificial Intelligence
- Clinical Documentation
- EHR Integration
- FHIR
website: https://www.aren.com/
---
