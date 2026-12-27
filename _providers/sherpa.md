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
- group: company
  title: ''
  type: Website
  url: https://sherpahq.ai
- group: company
  title: ''
  type: About
  url: https://sherpahq.ai/company
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sherpahq.ai/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sherpahq.ai/privacy
- group: auth
  href: https://artifacts.apis.io/sherpa/security/sherpa-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/sherpa-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/sherpa/security/sherpa-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/sherpa-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/sherpa/security/sherpa-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sherpa-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/sherpa/well-known/sherpa-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sherpa-well-known.yml
- group: auth
  href: https://artifacts.apis.io/sherpa/well-known/sherpa-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/sherpa-security.txt
- group: commercial
  href: https://artifacts.apis.io/sherpa/terms/sherpa-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/sherpa-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/sherpa/privacy/sherpa-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/sherpa-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/sherpa/eligibility/sherpa-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/sherpa-eligibility.yml
created: '2026-07-17'
description: 'sherpa is an AI operating system for External Workforce Management (EWM) that runs an enterprise''s contingent-labor program end to end with autonomous agents, replacing the work traditionally done by a VMS (Vendor Management System) and MSP (Managed Service Provider). Its agents cover every phase of an external engagement: autonomous intake and classification from Slack, email, Teams or voice; collaborative scope, role and budget drafting; autonomous sourcing with market-benchmarked rates and ranked candidates and suppliers; coordinated screening interviews scored against a weighted rubric; autonomous hiring and onboarding (documents, background and compliance checks, contracts, provisioning, hardware and badges); and active management and payment with a dedicated PM agent, live spend visibility and flexible payouts once outcomes are verified. One platform spans every worker type — contingent labor, freelancers / independent contractors (with a built-in Agent of Record), SOW
  / services engagements, and, coming soon, AI agents as a managed worker type — with rate intelligence, compliance management and analytics built in. sherpa launched out of stealth with a $2.2M pre-seed round and is backed by Seedcamp and Y Combinator.'
image: https://sherpahq.ai/og-image.jpg
layout: provider
modified: '2026-07-21'
name: sherpa
nav: Providers
network: true
overview: sherpa is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, External Workforce Management, Vendor Management System, Managed Service Providers, and AI Agents.
random_paper: 3
score:
  band: emerging
  composite: 12.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.46
      facet: regulatory
      mean: 18.8
      score: 21.9
      weight: 0.15
    base: 12.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.78
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 9.5
  previous_composite: 12.8
  provenance: null
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 21.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/sherpa/sherpa-2026-09-02T155145.png
security:
- kind: domain-security
  name: sherpa Domain Security
  slug: sherpa-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: sherpa Vulnerability Disclosure
  slug: sherpa-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: sherpa
tags:
- Company
- External Workforce Management
- Vendor Management System
- Managed Service Providers
- AI Agents
- Contingent Labor
- Freelancer Management
- Staffing
- Procurement
- Human Resources
website: https://sherpahq.ai
---
