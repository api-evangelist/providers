---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  - '{''url'': ''https://getpequity.com'', ''status'': 301, ''note'': ''declared website redirects to https://pequity.com/ — a different registrable domain (getpequity.com -> pequity.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
  url: https://getpequity.com
- group: build
  title: ''
  type: Integrations
  url: https://pequity.com/integrations
- group: commercial
  title: ''
  type: Pricing
  url: https://pequity.com/pricing
- group: company
  title: ''
  type: Blog
  url: https://blog.pequity.com/
- group: start
  title: ''
  type: Login
  url: https://pequity.app/login
- group: start
  title: ''
  type: SignUp
  url: https://pequity.com/get-started
- group: commercial
  title: ''
  type: TermsOfService
  url: https://pequity.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://pequity.com/privacy
- group: auth
  title: ''
  type: TrustCenter
  url: https://pequity.com/security-overview
- group: auth
  title: ''
  type: Compliance
  url: https://pequity.com/security-overview
- group: auth
  href: https://artifacts.apis.io/getpequity/security/getpequity-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/getpequity-domain-security.yml
- group: design
  href: https://artifacts.apis.io/getpequity/conformance/getpequity-conformance.yml
  title: ''
  type: Conformance
  url: conformance/getpequity-conformance.yml
- group: agent
  href: https://artifacts.apis.io/getpequity/llms/getpequity-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/getpequity-llms.txt
- group: commercial
  href: https://artifacts.apis.io/getpequity/terms/getpequity-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/getpequity-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/getpequity/compliance/getpequity-compliance.yml
  title: ''
  type: Attestations
  url: compliance/getpequity-compliance.yml
- group: other
  href: https://artifacts.apis.io/getpequity/eligibility/getpequity-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/getpequity-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/getpequity/ai-preferences/getpequity-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/getpequity-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/getpequity/data-license/getpequity-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/getpequity-data-license.yml
created: '2026-07-17'
description: Pequity is a compensation management software platform that helps HR, compensation, and finance teams plan pay cycles, manage pay ranges, benchmark salaries, run approval workflows, and share employee compensation portals. It combines the familiarity of a spreadsheet with automation at scale, and syncs compensation data through integrations with HRIS and applicant tracking systems such as Workday, BambooHR, SuccessFactors, Greenhouse, Lever, and Ashby. Pequity maintains SOC 2 Type 2 and GDPR compliance. It was surfaced as a portfolio company of Norwest Venture Partners. No public developer API is currently published; this profile captures the company's identity, security posture, and trust surface.
image: https://cdn.prod.website-files.com/679469d3c4d8b900eab7009a/67ad1617851f27c9c398d61c_Pequity.com%20Opengraph%202025.png
layout: provider
modified: '2026-07-19'
name: Pequity
nav: Providers
network: true
overview: 'Pequity is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Compensation, Human Resources, Payroll, and Software-as-a-Service.


  Pequity''s developer surface includes pricing, engineering blog, signup flow, and 15 more developer resources.'
random_paper: 25
score:
  band: emerging
  composite: 21.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 18.8
      score: 20.0
      weight: 0.15
    base: 20.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.12
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 21.1
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 20.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/getpequity/getpequity-2026-08-07T165804.png
security:
- kind: domain-security
  name: Pequity Domain Security
  slug: getpequity-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Pequity Trust Center
  slug: getpequity-trust-center
  summary_line: SOC 2 Type 2, GDPR
slug: getpequity
tags:
- Company
- Compensation
- Human Resources
- Payroll
- Software-as-a-Service
- Total Rewards
- Compensation Management
website: https://getpequity.com
---
