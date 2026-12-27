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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 16.9
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 5
asyncapis:
- description: ''
  name: Pyn Webhooks
  slug: pyn-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/pyn/plans/pyn-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/pyn-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://www.pynhq.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.pynhq.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://www.pynhq.com/blog
- group: operate
  title: ''
  type: Support
  url: https://intercom.help/pyn/en/collections/3339372-public-pyn-help-support
- group: start
  title: ''
  type: Login
  url: https://app.pyn.ai/sign-in
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.pynhq.com/info/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.pynhq.com/info/privacy-policy/
- group: auth
  title: ''
  type: Security
  url: https://www.pynhq.com/security/
- group: auth
  title: ''
  type: Compliance
  url: https://www.pynhq.com/security/
- group: auth
  href: https://artifacts.apis.io/pyn/security/pyn-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/pyn-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/pyn/security/pyn-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/pyn-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/pyn/security/pyn-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pyn-domain-security.yml
- group: design
  href: https://artifacts.apis.io/pyn/asyncapi/pyn-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/pyn-webhooks.yml
- group: commercial
  href: https://artifacts.apis.io/pyn/terms/pyn-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/pyn-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/pyn/privacy/pyn-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/pyn-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/pyn/compliance/pyn-compliance.yml
  title: ''
  type: Attestations
  url: compliance/pyn-compliance.yml
- group: other
  href: https://artifacts.apis.io/pyn/eligibility/pyn-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/pyn-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/pyn/data-license/pyn-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/pyn-data-license.yml
created: '2026-07-17'
description: Pyn is an HR automation platform ("Productivity for AI-First Organizations") that helps people teams streamline the employee lifecycle through automated communications, manager enablement, and personalized employee journeys. It offers an HR marketplace of pre-built automation templates plus custom AI agent capabilities covering onboarding, manager nudges and training, company-wide communications, performance-review processes, and Slack-based engagement such as peer recognition and sentiment polling. Pyn connects to 40+ HR, comms, SSO, and AI systems (ADP, Workday, BambooHR, Rippling, Slack, Microsoft Teams, Okta, Anthropic, OpenAI) and can fire outbound webhooks to Zapier, n8n, AutomateNow, or a customer's own systems on key employee moments. Pyn is backed by a16z and Accel. This profile is maintained in the API Evangelist network; Pyn publishes no public REST API or developer portal, so this record captures its security, webhook, and identity surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/pyn.png
layout: provider
modified: '2026-07-20'
name: Pyn
nav: Providers
network: true
overview: 'Pyn is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Human Resources, Employee Experience, Employee Onboarding, and Internal Communications.


  The Pyn catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Pyn''s developer surface includes pricing, engineering blog, support, and 16 more developer resources.'
plans:
- name: Pyn Plans Pricing
  plan_count: 1
  slug: pyn-plans-pricing
random_paper: 23
score:
  band: thin
  composite: 35.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.88
      facet: regulatory
      mean: 18.8
      score: 24.7
      weight: 0.15
    base: 34.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.63
  coverage:
    artifact_dirs: 12
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 83.0
    contract_governance: 0.0
    contract_quality: 39.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 16.7
  previous_composite: 35.6
  provenance: null
  regulatory:
    applies: true
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 24.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/pyn/pyn-2026-09-02T152357.png
security:
- kind: domain-security
  name: Pyn Domain Security
  slug: pyn-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Pyn Vulnerability Disclosure
  slug: pyn-vulnerability-disclosure
  summary_line: contact published
- kind: trust-center
  name: Pyn Trust Center
  slug: pyn-trust-center
  summary_line: SOC 2 Type 2, GDPR
slug: pyn
tags:
- Company
- Human Resources
- Employee Experience
- Employee Onboarding
- Internal Communications
- HR Automation
- Employee Engagement
- Artificial Intelligence
website: https://www.pynhq.com/
---
