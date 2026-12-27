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
  url: https://terminal.io
- group: company
  title: ''
  type: Blog
  url: https://www.terminal.io/blog
- group: operate
  title: ''
  type: Support
  url: https://www.terminal.io/contact
- group: start
  title: ''
  type: SignUp
  url: https://app.terminal.io/onboarding
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.terminal.io/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.terminal.io/terms-of-use
- group: agent
  href: https://artifacts.apis.io/terminal/well-known/terminal-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/terminal-well-known.yml
- group: auth
  href: https://artifacts.apis.io/terminal/well-known/terminal-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/terminal-security.txt
- group: auth
  href: https://artifacts.apis.io/terminal/security/terminal-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/terminal-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/terminal/security/terminal-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/terminal-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/terminal/security/terminal-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/terminal-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/terminal/terms/terminal-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/terminal-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/terminal/privacy/terminal-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/terminal-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/terminal/eligibility/terminal-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/terminal-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/terminal/ai-preferences/terminal-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/terminal-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/terminal/data-license/terminal-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/terminal-data-license.yml
created: '2026-07-17'
description: Terminal (terminal.io) is a talent platform for hiring vetted remote and nearshore software engineers for full-time, contract, and contract-to-hire roles. It combines AI-fluency assessment and technical vetting (accepting roughly the top 7% of applicants) with Employer of Record (EOR) services that handle HR, payroll, and benefits across 180+ countries, sourcing engineers from Latin America, Canada, and Europe. Terminal is a B2B staffing and hiring platform rather than an API provider — it publishes no public developer API, SDK, or developer portal. Backed by 8VC and Lightspeed Venture Partners; added to the API Evangelist network as a company profile.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/terminal.png
layout: provider
modified: '2026-07-21'
name: Terminal
nav: Providers
network: true
overview: 'Terminal is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Recruiting, Talent, Hiring, and Software Engineering.


  Terminal''s developer surface includes engineering blog, support, signup flow, and 13 more developer resources.'
random_paper: 20
score:
  band: emerging
  composite: 14.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.46
      facet: regulatory
      mean: 18.8
      score: 21.9
      weight: 0.15
    base: 13.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.3
  coverage:
    artifact_dirs: 11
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
    discoverability: 48.2
    operational_transparency: 9.5
  previous_composite: 14.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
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
screenshot: https://apis.io/screenshots/terminal/terminal-2026-09-02T163132.png
security:
- kind: domain-security
  name: Terminal Domain Security
  slug: terminal-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Terminal Vulnerability Disclosure
  slug: terminal-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: terminal
tags:
- Company
- Recruiting
- Talent
- Hiring
- Software Engineering
- Employer of Record
- Remote Work
website: https://terminal.io
---
