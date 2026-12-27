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
- group: agent
  href: https://artifacts.apis.io/paratus-health/llms/paratus-health-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/paratus-health-llms.txt
- group: other
  href: https://artifacts.apis.io/paratus-health/hosts/paratus-health-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/paratus-health-hosts.yml
- group: build
  href: https://artifacts.apis.io/paratus-health/integrations/paratus-health-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/paratus-health-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/paratus-health/vendors/paratus-health-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/paratus-health-vendors.yml
- group: auth
  href: https://artifacts.apis.io/paratus-health/security/paratus-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/paratus-health-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://paratushealth.com/
- group: start
  title: ''
  type: Login
  url: https://dashboard.paratushealth.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.paratushealth.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.paratushealth.com/terms-of-service
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/paratus-health
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.paratushealth.com/privacy-policy
coverage:
  checked: '2026-12-23'
  detail: Paratus Health sells a done-for-you AI front-desk service (its llms.txt says the Paratus team handles all technical implementation and EHR integration); the site publishes no developer docs, API reference, spec or pricing, and the only machine surface is the customer login at dashboard.paratushealth.com.
  evidence:
  - status: 200
    url: https://www.paratushealth.com/
  - status: 200
    url: https://paratushealth.com/llms.txt
  - status: 200
    url: https://dashboard.paratushealth.com/
  - status: 404
    url: https://www.paratushealth.com/blog
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Paratus Health, Inc. (Menlo Park, CA; Y Combinator W25) builds 24/7 AI voice, text and chat agents for healthcare practices -- an automated front desk that handles patient intake and scheduling, after-hours triage and routing, appointment reminders and confirmations, and clinical documentation support, with EHR integration and staff training implemented by the Paratus team. It publishes no public developer API; customers use a hosted dashboard.
image: https://cdn.prod.website-files.com/68b13bad76f946d733e2ac0b/68b13bad76f946d733e2ad28_RLogo.png
layout: provider
modified: '2026-12-23'
name: Paratus Health
nav: Providers
network: true
overview: Paratus Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Artificial Intelligence, Voice Agents, and Patient Scheduling.
plans:
- name: Paratus Health Plans Pricing
  plan_count: 0
  slug: paratus-health-plans-pricing
random_paper: 3
score:
  band: emerging
  composite: 11.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 12.1
      score: 10.1
      weight: 0.15
    base: 11.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.4
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 4.8
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 10.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Paratus Health Domain Security
  slug: paratus-health-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: paratus-health
tags:
- Company
- Healthcare
- Artificial Intelligence
- Voice Agents
- Patient Scheduling
- Medical Practices
- HIPAA
website: https://paratushealth.com/
---
