---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: verified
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: REST API for reading users, groups, members, sections, shift types, locations, time off, swaps, open shifts, holidays, worked time and time-clock entries, creating users, and reading pay periods, payr
  name: YouShift REST API
  slug: youshift-rest-api
artifact_total: 6
asyncapis:
- description: ''
  name: Youshift Webhooks
  slug: youshift-webhooks
common:
- group: auth
  href: https://artifacts.apis.io/youshift/well-known/youshift-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/youshift-help-security.txt
- group: commercial
  href: https://artifacts.apis.io/youshift/plans/youshift-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/youshift-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/youshift/asyncapi/youshift-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/youshift-webhooks.yml
- group: auth
  href: https://artifacts.apis.io/youshift/authentication/youshift-authentication.yml
  title: ''
  type: Authentication
  url: authentication/youshift-authentication.yml
- group: design
  href: https://artifacts.apis.io/youshift/conformance/youshift-conformance.yml
  title: ''
  type: Conformance
  url: conformance/youshift-conformance.yml
- group: agent
  href: https://artifacts.apis.io/youshift/llms/youshift-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/youshift-llms.txt
- group: agent
  href: https://artifacts.apis.io/youshift/well-known/youshift-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/youshift-well-known.yml
- group: other
  href: https://artifacts.apis.io/youshift/hosts/youshift-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/youshift-hosts.yml
- group: build
  href: https://artifacts.apis.io/youshift/integrations/youshift-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/youshift-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/youshift/vendors/youshift-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/youshift-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://dev.youshift.com/
- group: auth
  href: https://artifacts.apis.io/youshift/security/youshift-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/youshift-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.youshift.com/
- group: company
  title: ''
  type: Blog
  url: https://www.youshift.com/blog
- group: start
  title: ''
  type: Login
  url: https://www.youshift.com/login
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.youshift.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.youshift.com/terms
- group: operate
  title: ''
  type: Support
  url: https://help.youshift.com/en/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/you-shift/
- group: commercial
  title: ''
  type: Pricing
  url: https://youshift.com/about
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.youshift.com/privacy
- group: other
  title: ''
  type: DataResidency
  url: https://youshift.com/scheduling-integrations
- group: other
  title: ''
  type: ExitAssistance
  url: https://youshift.com/about
created: '2026-12-24'
description: YouShift is healthcare staff scheduling software for physician groups and health systems, run by YouShift Corp. (New York, with an office in Spain; Y Combinator W25). One record carries each assignment from scheduling rules through credentialing, worked time and reviewable gross pay, with open shifts, contracts and YouShift AI. It exposes a REST API authenticated with administrator-issued API keys, signed HMAC-SHA256 webhooks and scheduled XML timesheet exports; the full API reference is not publicly linked.
image: https://youshift.com/og-card.png
layout: provider
modified: '2026-12-24'
name: YouShift
nav: Providers
network: true
overview: 'YouShift is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Scheduling, Workforce Management, and Physician Scheduling.


  The YouShift catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  YouShift''s developer surface includes authentication, engineering blog, support, pricing, and 19 more developer resources.'
plans:
- name: YouShift Plans Pricing
  plan_count: 2
  slug: youshift-plans-pricing
random_paper: 11
rate_limits:
- limit_count: 1
  name: YouShift Rate Limits
  slug: youshift-rate-limits
score:
  band: developing
  composite: 42.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.59
      facet: regulatory
      mean: 12.1
      score: 29.4
      weight: 0.15
    base: 40.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 42.89
  coverage:
    artifact_dirs: 12
    catalog_earned: 48.0
    catalog_earned_first_party: 16.0
    catalog_gap: 67.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 53.2
    contract_governance: 18.2
    contract_quality: 39.0
    developer_ergonomics: 27.9
    discoverability: 75.0
    operational_transparency: 35.7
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
    score: 29.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: YouShift Authentication
  slug: youshift-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: YouShift Domain Security
  slug: youshift-domain-security
  summary_line: TLSv1.3 · DMARC
slug: youshift
tags:
- Company
- Healthcare
- Scheduling
- Workforce Management
- Physician Scheduling
- Payroll
- Credentialing
- Webhook
website: https://www.youshift.com/
---
