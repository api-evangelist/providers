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
artifact_total: 3
common:
- group: company
  title: ''
  type: Website
  url: https://www.getbenepass.com/
- group: build
  title: ''
  type: Integrations
  url: https://getbenepass.com/platform/integrations
- group: operate
  title: ''
  type: Support
  url: https://support.getbenepass.com/en/
- group: company
  title: ''
  type: Blog
  url: https://getbenepass.com/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://getbenepass.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://getbenepass.com/terms-of-service
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/benepass
- group: start
  title: ''
  type: Login
  url: https://app.getbenepass.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.getbenepass.com/
- group: design
  href: https://artifacts.apis.io/benepass/lifecycle/benepass-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/benepass-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/benepass/security/benepass-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/benepass-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.getbenepass.com/
- group: auth
  title: ''
  type: Security
  url: https://www.getbenepass.com/.well-known/security.txt
- group: auth
  href: https://artifacts.apis.io/benepass/security/benepass-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/benepass-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/benepass/security/benepass-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/benepass-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/benepass/well-known/benepass-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/benepass-security.txt
- group: agent
  href: https://artifacts.apis.io/benepass/well-known/benepass-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/benepass-well-known.yml
- group: agent
  href: https://artifacts.apis.io/benepass/llms/benepass-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/benepass-llms.txt
- group: commercial
  href: https://artifacts.apis.io/benepass/terms/benepass-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/benepass-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/benepass/privacy/benepass-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/benepass-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/benepass/eligibility/benepass-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/benepass-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/benepass/ai-preferences/benepass-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/benepass-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/benepass/data-license/benepass-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/benepass-data-license.yml
created: '2026-07-17'
description: Benepass is a financial-technology platform for flexible, compliant employee benefits — one platform and one card covering pre-tax accounts (HSA, FSA, HRA), Lifestyle Spending Accounts (LSAs), and programs for wellness, professional development, family care, food, and commuter benefits. Benepass integrates with employer HRIS and payroll systems (via API, SFTP, and Workday RaaS) to automate benefit enrollment, contributions, and deductions for global, distributed teams. Benepass does not currently publish a public developer API; this profile captures its public trust, security, and company surface.
image: https://app.getbenepass.com/logo192.png
layout: provider
modified: '2026-07-18'
name: Benepass
nav: Providers
network: true
overview: 'Benepass is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Employee Benefits, Human Resources, and Payroll.


  Benepass'' developer surface includes support, engineering blog, and 21 more developer resources.'
random_paper: 9
score:
  band: emerging
  composite: 19.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.8
      facet: regulatory
      mean: 18.8
      score: 24.1
      weight: 0.15
    base: 18.89
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.69
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 16.7
  previous_composite: 19.7
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 24.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/benepass/benepass-2026-07-25T202727.png
security:
- kind: domain-security
  name: Benepass Domain Security
  slug: benepass-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Benepass Vulnerability Disclosure
  slug: benepass-vulnerability-disclosure
  summary_line: Hackerone · security.txt · contact published
- kind: trust-center
  name: Benepass Trust Center
  slug: benepass-trust-center
  summary_line: SOC 2 Type 2, HITRUST e1, HIPAA, GDPR, CCPA
slug: benepass
tags:
- Company
- Fintech
- Employee Benefits
- Human Resources
- Payroll
- Benefits Administration
- Health Savings Account
- Lifestyle Spending Account
website: https://www.getbenepass.com/
---
