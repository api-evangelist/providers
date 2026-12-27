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
artifact_total: 3
common:
- group: commercial
  title: ''
  type: Pricing
  url: https://asendia.ai/pricing
- group: commercial
  href: https://artifacts.apis.io/asendia-ai/plans/asendia-ai-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/asendia-ai-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/asendia-ai/security/asendia-ai-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/asendia-ai-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/asendia-ai/security/asendia-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/asendia-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://asendia.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.asendia.ai/
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.asendia.ai/index.md
- group: company
  title: ''
  type: Blog
  url: https://asendia.ai/blogs
- group: operate
  title: ''
  type: Support
  url: https://asendia.ai/talk-to-founders
- group: commercial
  title: ''
  type: TermsOfService
  url: https://asendia.ai/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://asendia.ai/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/asendia-ai/
- group: agent
  href: https://artifacts.apis.io/asendia-ai/llms/asendia-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/asendia-ai-llms.txt
- group: auth
  title: ''
  type: Compliance
  url: https://asendia.ai/security
- group: design
  href: https://artifacts.apis.io/asendia-ai/conformance/asendia-ai-conformance.yml
  title: ''
  type: Conformance
  url: conformance/asendia-ai-conformance.yml
- group: commercial
  href: https://artifacts.apis.io/asendia-ai/terms/asendia-ai-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/asendia-ai-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/asendia-ai/privacy/asendia-ai-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/asendia-ai-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/asendia-ai/compliance/asendia-ai-compliance.yml
  title: ''
  type: Attestations
  url: compliance/asendia-ai-compliance.yml
- group: other
  href: https://artifacts.apis.io/asendia-ai/eligibility/asendia-ai-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/asendia-ai-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/asendia-ai/ai-preferences/asendia-ai-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/asendia-ai-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/asendia-ai/data-license/asendia-ai-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/asendia-ai-data-license.yml
created: '2026-07-17'
description: Asendia AI builds AI-powered recruitment agents for staffing agencies and enterprise talent teams. The platform clones a top recruiter's screening logic and outreach style into autonomous AI agents that source, screen, and submit candidates around the clock across phone, SMS, WhatsApp, and email. Its AI interview agent ("Sarah") conducts voice screens, its AI sourcing agent uses semantic search to match candidates by meaning rather than keywords, and compatibility reports deliver ready-to-hire shortlists in hours instead of weeks. Asendia AI integrates with 50+ applicant tracking systems (including JobDiva and Recruiterflow) and serves healthcare, IT, and light-industrial staffing. Founded in 2025 in San Francisco and backed by Y Combinator (Spring 2026 batch). This profile is maintained by API Evangelist; the company publishes product documentation but no public developer API at this time.
image: https://asendia.ai/images/social_sharing_banner2.png
layout: provider
modified: '2026-07-18'
name: Asendia AI
nav: Providers
network: true
overview: 'Asendia AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Recruiting, Staffing, and Human Resources.


  Asendia AI''s developer surface includes pricing, documentation, getting-started guide, engineering blog, support, and 16 more developer resources.'
plans:
- name: Asendia AI Plans Pricing
  plan_count: 5
  slug: asendia-ai-plans-pricing
random_paper: 12
score:
  band: thin
  composite: 28.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.03
      facet: regulatory
      mean: 18.8
      score: 18.6
      weight: 0.15
    base: 28.2
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.17
  coverage:
    artifact_dirs: 15
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 74.5
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 28.2
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 2
    matched_via: weak_tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 18.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/asendia-ai/asendia-ai-2026-07-25T201408.png
security:
- kind: domain-security
  name: Asendia AI Domain Security
  slug: asendia-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Asendia AI Trust Center
  slug: asendia-ai-trust-center
  summary_line: SOC 2, ISO 27001, HIPAA, GDPR
slug: asendia-ai
tags:
- Company
- Artificial Intelligence
- Recruiting
- Staffing
- Human Resources
- AI Agents
- Recruiting Automation
- Candidate Screening
- ATS Integration
- Talent Sourcing
website: https://asendia.ai/
---
