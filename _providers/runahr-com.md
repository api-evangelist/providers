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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: agent
  href: https://artifacts.apis.io/runahr-com/llms/runahr-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/runahr-com-llms.txt
- group: commercial
  href: https://artifacts.apis.io/runahr-com/plans/runahr-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/runahr-com-plans-pricing.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.runahr.com/
- group: auth
  href: https://artifacts.apis.io/runahr-com/security/runahr-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/runahr-com-trust-center.yml
- group: agent
  href: https://artifacts.apis.io/runahr-com/well-known/runahr-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/runahr-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/runahr-com/hosts/runahr-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/runahr-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/runahr-com/integrations/runahr-com-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/runahr-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/runahr-com/vendors/runahr-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/runahr-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/runahr-com/security/runahr-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/runahr-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://runahr.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://runahr.com/mx/precios/
- group: operate
  title: ''
  type: Support
  url: https://runahr.com/mx/soporte/
- group: start
  title: ''
  type: Login
  url: https://app.runahr.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://legal.runahr.com/?doc=general-terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://legal.runahr.com/?doc=privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/runahr
- group: company
  title: ''
  type: LinkedIn
  url: https://mx.linkedin.com/company/runahr
- group: other
  title: ''
  type: X
  url: https://x.com/runahr
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://legal.runahr.com/?doc=privacy-policy
created: '2026-12-23'
description: Runa (Runa HR) is a Y Combinator-backed HR and payroll software company headquartered in Mexico and serving Latin America. Its cloud platform covers payroll (CFDI 4.0, IMSS/INFONAVIT), employee records, absences, attendance, documents, assets, workplace climate, internal communication, onboarding/offboarding, performance, recruiting and training, plus AI agents, payroll outsourcing and employee benefits. Runa says it offers integrations and APIs to connect with ERP, HRIS, accounting and time-attendance systems, but publishes no public API documentation.
layout: provider
modified: '2026-12-23'
name: Runa
nav: Providers
network: true
overview: 'Runa is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Human Resources, Payroll, HRIS, and Mexico.


  Runa''s developer surface includes pricing, support, and 17 more developer resources.'
plans:
- name: Runa Plans Pricing
  plan_count: 4
  slug: runahr-com-plans-pricing
random_paper: 20
rate_limits:
- limit_count: 0
  name: Runa Rate Limits
  slug: runahr-com-rate-limits
score:
  band: emerging
  composite: 22.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.54
      facet: regulatory
      mean: 18.8
      score: 22.4
      weight: 0.15
    base: 21.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.18
  coverage:
    artifact_dirs: 9
    catalog_earned: 37.0
    catalog_earned_first_party: 12.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 74.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 51.8
    operational_transparency: 4.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 22.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Runa Domain Security
  slug: runahr-com-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: Runa Trust Center
  slug: runahr-com-trust-center
  summary_line: SOC 1 Type I, SOC 2 Type I
slug: runahr-com
tags:
- Company
- Human Resources
- Payroll
- HRIS
- Mexico
- Latin America
- Software-as-a-Service
website: https://runahr.com/
---
