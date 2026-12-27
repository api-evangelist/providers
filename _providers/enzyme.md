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
  href: https://artifacts.apis.io/enzyme/security/enzyme-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/enzyme-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.enzyme.com/
- group: other
  title: ''
  type: Product
  url: https://www.enzyme.com/product/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.enzyme.com/plans/
- group: company
  title: ''
  type: Blog
  url: https://www.enzyme.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://www.enzyme.com/about/contact-us/
- group: start
  title: Request a Demo
  type: SignUp
  url: https://www.enzyme.com/schedule-meeting/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.enzyme.com/wp-content/uploads/2023/04/Enzyme_TermsConditions.pdf
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.enzyme.com/privacy-policy/
- group: auth
  title: SOC 2 Type II & 21 CFR Part 11
  type: Compliance
  url: https://www.enzyme.com/
- group: design
  title: ''
  type: Conformance
  url: https://raw.githubusercontent.com/api-evangelist/enzyme/refs/heads/main/conformance/enzyme-conformance.yml
- group: auth
  title: ''
  type: DomainSecurity
  url: https://raw.githubusercontent.com/api-evangelist/enzyme/refs/heads/main/security/enzyme-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/enzymecorp/
- group: commercial
  href: https://artifacts.apis.io/enzyme/terms/enzyme-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/enzyme-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/enzyme/privacy/enzyme-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/enzyme-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/enzyme/compliance/enzyme-compliance.yml
  title: ''
  type: Attestations
  url: compliance/enzyme-compliance.yml
- group: other
  href: https://artifacts.apis.io/enzyme/eligibility/enzyme-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/enzyme-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/enzyme/ai-preferences/enzyme-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/enzyme-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/enzyme/data-license/enzyme-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/enzyme-data-license.yml
created: '2026-07-17'
description: 'Enzyme is a cloud-based electronic Quality Management System (eQMS) for the life sciences, serving medical device, digital health, and biopharma companies. The platform is 21 CFR Part 11 compliant and validated out-of-box, spanning the full product lifecycle: document control, change control, and training as core functions; design control, risk management, and supplier management for premarket; and audits, complaints, nonconformance, and CAPA for postmarket. It integrates with enterprise tools including Microsoft Office 365, Slack, Salesforce, Jira, GitHub, GitLab, Google Workspace, and Jenkins, and is designed to scale from startup through IPO-stage organizations. Enzyme was surfaced as a portfolio company of DCVC (Data Collective) and was acquired by Greenlight Guru.'
image: https://i0.wp.com/www.enzyme.com/wp-content/uploads/2023/04/logo_enzyme_white_.png?fit=529%2C200&ssl=1
layout: provider
modified: '2026-07-19'
name: Enzyme
nav: Providers
network: true
overview: 'Enzyme is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Quality Management, Life Sciences, Medical Devices, and Biopharma.


  Enzyme''s developer surface includes pricing, engineering blog, support, signup flow, and 15 more developer resources.'
random_paper: 24
score:
  band: emerging
  composite: 21.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.6
      facet: regulatory
      mean: 12.1
      score: 16.1
      weight: 0.15
    base: 20.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.34
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 21.3
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 16.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/enzyme/enzyme-2026-07-25T213456.png
security:
- kind: domain-security
  name: Enzyme Domain Security
  slug: enzyme-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: enzyme
tags:
- Company
- Quality Management
- Life Sciences
- Medical Devices
- Biopharma
- Digital Health
- Regulatory Compliance
- TechBio
website: https://www.enzyme.com/
---
