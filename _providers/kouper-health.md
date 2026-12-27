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
    markdown_negotiation: true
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
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/kouper-health/security/kouper-health-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kouper-health-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.kouperhealth.com/
- group: company
  title: ''
  type: About
  url: https://www.kouperhealth.com/about
- group: other
  title: ''
  type: Product
  url: https://www.kouperhealth.com/product
- group: company
  title: ''
  type: Blog
  url: https://www.kouperhealth.com/blog
- group: company
  title: ''
  type: Press
  url: https://www.kouperhealth.com/press
- group: operate
  title: ''
  type: Contact
  url: https://www.kouperhealth.com/contact
- group: operate
  title: ''
  type: Support
  url: https://www.kouperhealth.com/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.kouperhealth.com/content/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.kouperhealth.com/content/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/kouper/
- group: agent
  href: https://artifacts.apis.io/kouper-health/well-known/kouper-health-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kouper-health-well-known.yml
- group: agent
  href: https://artifacts.apis.io/kouper-health/llms/kouper-health-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kouper-health-llms.txt
- group: commercial
  href: https://artifacts.apis.io/kouper-health/terms/kouper-health-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/kouper-health-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/kouper-health/privacy/kouper-health-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/kouper-health-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/kouper-health/eligibility/kouper-health-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/kouper-health-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/kouper-health/ai-preferences/kouper-health-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/kouper-health-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/kouper-health/data-license/kouper-health-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/kouper-health-data-license.yml
created: '2026-07-17'
description: 'Kouper Health (Kouper) is a healthcare technology company building an AI-agent orchestration layer for care navigation, deployed on top of a provider organization''s existing EHR. The platform spans the full patient journey through three named agents: PRIMUS for patient access and inbound coordination (appointment scheduling, intake, insurance verification, missed-call recovery), ARCHIE for inpatient and post-acute navigation (discharge planning, home health attachment, LUPA risk), and CURA for ongoing care coordination and management (proactive outreach, reminders, check-ins, escalation). Kouper sells to health systems, independent and specialty provider groups, clinically integrated networks, risk-bearing entities, and payers, with multilingual patient engagement, human escalation, and HIPAA-compliant workflows. The company emerged from stealth in May 2025 with a $10M seed round led by General Catalyst with 25Madison and CVS Health Ventures, and operates out of New York,
  San Francisco, and Nashville. As of this profile Kouper publishes no public developer portal, API documentation, API reference, or machine-readable API artifacts — the product is delivered as a managed EHR-integrated service rather than a self-serve API.'
image: https://framerusercontent.com/assets/r0hO2SOHpkk6ahw4eLuEHBIN6g.png
layout: provider
modified: '2026-07-19'
name: Kouper Health
nav: Providers
network: true
overview: 'Kouper Health is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Health Tech, Artificial Intelligence, and AI Agents.


  Kouper Health''s developer surface includes engineering blog, support, and 16 more developer resources.'
random_paper: 17
score:
  band: emerging
  composite: 12.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.59
      facet: regulatory
      mean: 12.1
      score: 8.2
      weight: 0.15
    base: 13.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.91
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 57.1
    operational_transparency: 0.0
  previous_composite: 12.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kouper-health/kouper-health-2026-07-25T224246.png
security:
- kind: domain-security
  name: Kouper Health Domain Security
  slug: kouper-health-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: kouper-health
tags:
- Company
- Healthcare
- Health Tech
- Artificial Intelligence
- AI Agents
- Care Coordination
- Care Transitions
- Patient Engagement
- Electronic Health Records
- Patient Access
- Post-Acute Care
- Care Management
website: https://www.kouperhealth.com/
---
