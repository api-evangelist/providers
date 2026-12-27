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
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/amperos-health/security/amperos-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amperos-health-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/amperos-health/llms/amperos-health-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/amperos-health-llms.txt
- group: company
  title: ''
  type: Website
  url: https://www.amperos.com/
- group: company
  title: ''
  type: About
  url: https://www.amperos.com/about
- group: company
  title: ''
  type: Blog
  url: https://www.amperos.com/blog
- group: start
  title: ''
  type: SignUp
  url: https://www.amperos.com/request-a-demo
- group: start
  title: ''
  type: Login
  url: https://app.amperos.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.amperos.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.amperos.com/terms
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/amperos-health
- group: company
  title: ''
  type: Twitter
  url: https://x.com/amperoshealth
- group: commercial
  href: https://artifacts.apis.io/amperos-health/terms/amperos-health-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/amperos-health-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/amperos-health/privacy/amperos-health-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/amperos-health-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/amperos-health/eligibility/amperos-health-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/amperos-health-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/amperos-health/ai-preferences/amperos-health-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/amperos-health-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/amperos-health/data-license/amperos-health-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/amperos-health-data-license.yml
created: '2026-07-17'
description: Amperos Health (Amperos) is an AI-native insurance revenue recovery platform for healthcare providers. It uses agentic AI together with experienced revenue cycle management (RCM) specialists to run the full insurance collections process, from claim submission through denial resolution to payment. The platform automates first-touch routine tasks, works complex denials with specialist oversight, and adapts configurable workflows to each organization's procedures across specialties including orthopedics, cardiology, behavioral health, DME/HME, ophthalmology, anesthesiology, dermatology, urology, dental, and oncology. Amperos reports outcomes such as higher claim recovery, reduced accounts receivable backlogs, and lower cost to collect for the healthcare providers it serves. The company is backed by Uncork Capital and surfaced in the API Evangelist network as a venture-portfolio company. Amperos currently exposes a marketing and demo-request surface rather than a public developer
  API; this profile captures its public web properties and security posture.
image: https://www.amperos.com/opengraph-image.jpg
layout: provider
modified: '2026-07-17'
name: Amperos Health
nav: Providers
network: true
overview: 'Amperos Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Revenue Cycle Management, Medical Billing, and Insurance.


  Amperos Health''s developer surface includes engineering blog, signup flow, and 14 more developer resources.'
random_paper: 34
score:
  band: emerging
  composite: 13.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.28
      facet: regulatory
      mean: 16.6
      score: 8.1
      weight: 0.15
    base: 14.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.25
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 13.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 8.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/amperos-health/amperos-health-2026-07-25T200130.png
security:
- kind: domain-security
  name: Amperos Health Domain Security
  slug: amperos-health-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: amperos-health
tags:
- Company
- Healthcare
- Revenue Cycle Management
- Medical Billing
- Insurance
- Artificial Intelligence
- AI Agents
- Health Tech
- Claims
- Denial Management
website: https://www.amperos.com/
---
