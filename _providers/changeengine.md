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
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/changeengine/plans/changeengine-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/changeengine-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/changeengine/security/changeengine-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/changeengine-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.changeengine.com/
- group: agent
  href: https://artifacts.apis.io/changeengine/llms/changeengine-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/changeengine-llms.txt
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.changeengine.com/
- group: auth
  title: ''
  type: Compliance
  url: https://trust.changeengine.com/
- group: design
  href: https://artifacts.apis.io/changeengine/conformance/changeengine-conformance.yml
  title: ''
  type: Conformance
  url: conformance/changeengine-conformance.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://www.changeengine.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.changeengine.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.changeengine.com/privacy-statement
- group: company
  title: ''
  type: Blog
  url: https://www.changeengine.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.changeengine.com/contact
- group: start
  title: ''
  type: Login
  url: https://app.changeengine.com/
- group: start
  title: ''
  type: SignUp
  url: https://www.changeengine.com/demo
- group: commercial
  href: https://artifacts.apis.io/changeengine/terms/changeengine-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/changeengine-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/changeengine/privacy/changeengine-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/changeengine-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/changeengine/compliance/changeengine-compliance.yml
  title: ''
  type: Attestations
  url: compliance/changeengine-compliance.yml
- group: other
  href: https://artifacts.apis.io/changeengine/eligibility/changeengine-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/changeengine-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/changeengine/data-license/changeengine-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/changeengine-data-license.yml
created: '2026-07-17'
description: ChangeEngine is an AI-enabled internal communications and employee engagement platform for HR, People, and Internal Comms teams. Founded in 2020 and headquartered in the United States, it combines marketing technology with people operations to automate, personalize, and measure internal messages across email, Slack, Microsoft Teams, SMS, and digital signage. Core products include a Workforce Communication Orchestrator, Employee Journey Builder, AI Content Creation Studio, Rewards & Recognition Automation, a Two-Way SMS Text Agent, Surveys & Listening Intelligence, and Engagement Analytics. ChangeEngine integrates with 50+ HRIS systems (Workday, BambooHR, UKG), Active Directory/Okta, and Microsoft 365/Google Workspace to enrich messaging with real-time employee data. It publishes an llms.txt and a Security & Trust Center, and is SOC 2 certified and GDPR compliant, but exposes no public first-party developer API.
image: https://www.changeengine.com/logo.svg
layout: provider
modified: '2026-07-18'
name: ChangeEngine
nav: Providers
network: true
overview: 'ChangeEngine is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Software-as-a-Service, Human Resources, Internal Communications, and Employee Engagement.


  ChangeEngine''s developer surface includes pricing, engineering blog, support, signup flow, and 15 more developer resources.'
plans:
- name: ChangeEngine Plans Pricing
  plan_count: 3
  slug: changeengine-plans-pricing
random_paper: 4
score:
  band: thin
  composite: 28.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.85
      facet: regulatory
      mean: 18.8
      score: 24.5
      weight: 0.15
    base: 27.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.28
  coverage:
    artifact_dirs: 12
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 91.5
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 28.3
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 24.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/changeengine/changeengine-2026-07-25T205054.png
security:
- kind: domain-security
  name: ChangeEngine Domain Security
  slug: changeengine-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: ChangeEngine Trust Center
  slug: changeengine-trust-center
  summary_line: SOC 2, GDPR
slug: changeengine
tags:
- Company
- Software-as-a-Service
- Human Resources
- Internal Communications
- Employee Engagement
- People Operations
- Employee Experience
- Artificial Intelligence
website: https://www.changeengine.com/
---
