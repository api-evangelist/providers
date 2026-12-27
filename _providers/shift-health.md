---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: docs
  title: ''
  type: Documentation
  url: https://dev.shifthealth.io/
- group: other
  href: https://artifacts.apis.io/shift-health/hosts/shift-health-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/shift-health-hosts.yml
- group: build
  href: https://artifacts.apis.io/shift-health/integrations/shift-health-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/shift-health-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/shift-health/vendors/shift-health-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/shift-health-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://www.shifthealth.io/platform/security
- group: auth
  href: https://artifacts.apis.io/shift-health/security/shift-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/shift-health-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.shifthealth.io
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.shifthealth.io/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.shifthealth.io/terms/
- group: start
  title: ''
  type: Login
  url: https://app.shifthealth.io/
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.shifthealth.io/privacy/
coverage:
  checked: '2026-12-23'
  detail: shifthealth.io markets AI agents and a licensable Agent OS for healthcare practices behind "Book a demo", publishes no API reference, SDK, llms.txt or spec, and dev/app/console.shifthealth.io all serve only a login single-page app.
  evidence:
  - status: 200
    url: https://www.shifthealth.io/platform/
  - status: 200
    url: https://dev.shifthealth.io/
  - status: 404
    url: https://www.shifthealth.io/llms.txt
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: 'Shift Health, Inc. (Y Combinator-backed) builds AI agents for healthcare practices: Patient Access, RCM and Contact Center agents that handle referrals, insurance verification, prior authorization, scheduling, charge capture, denial management and patient balances inside the practice EHR (athenahealth, NextGen, AdvancedMD, eClinicalWorks, ModMed and others), plus Agent OS, a licensable platform for building, testing and running agents. It publishes no public API, SDK or developer documentation.'
image: https://www.shifthealth.io/og/shift.png
layout: provider
modified: '2026-12-23'
name: Shift Health
nav: Providers
network: true
overview: 'Shift Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include AI Agents, Healthcare Practices, Patient Access, Contact Center, and Document Management.


  Shift Health''s developer surface includes documentation and 10 more developer resources.'
plans:
- name: Shift Health Plans Pricing
  plan_count: 0
  slug: shift-health-plans-pricing
random_paper: 17
score:
  band: emerging
  composite: 13.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.46
      facet: regulatory
      mean: 12.1
      score: 15.2
      weight: 0.15
    base: 13.46
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.92
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 48.2
    operational_transparency: 9.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Shift Health Domain Security
  slug: shift-health-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: shift-health
tags:
- AI Agents
- Healthcare Practices
- Patient Access
- Contact Center
- Document Management
- Security
- Compliance
website: https://www.shifthealth.io
---
