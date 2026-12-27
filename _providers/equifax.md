---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
  - authentication
  - scopes
  - rate-limits
  - security
  - sandbox
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 7.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'The Equifax API platform provides programmatic access to Equifax''s consumer credit information, including credit reports, credit scores, identity verification, and fraud detection. APIs are organized '
  name: Equifax API
  slug: equifax
artifact_total: 9
common:
- group: operate
  href: https://artifacts.apis.io/equifax/rate-limits/equifax-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/equifax-rate-limits.yml
- group: auth
  href: https://artifacts.apis.io/equifax/security/equifax-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/equifax-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Equifax-Public
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/equifax
- group: company
  title: ''
  type: Website
  url: https://www.equifax.com/
- group: build
  title: ''
  type: Integrations
  url: https://www.equifax.com/business/partners/googlecloud
- group: company
  title: ''
  type: Blog
  url: https://www.equifax.com/newsroom/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.equifax.com/
- group: start
  title: ''
  type: SignUp
  url: https://developer.equifax.com/user/register
- group: start
  title: ''
  type: Login
  url: https://developer.equifax.com/user/login
- group: operate
  title: ''
  type: Support
  url: https://developer.equifax.com/contact
- group: commercial
  title: ''
  type: TermsOfService
  url: https://developer.equifax.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.equifax.com/privacy/privacy-statement
- group: agent
  href: https://artifacts.apis.io/equifax/llms/equifax-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/equifax-llms.txt
- group: build
  href: https://artifacts.apis.io/equifax/packages/equifax-packages.yml
  title: ''
  type: Packages
  url: packages/equifax-packages.yml
- group: design
  href: https://artifacts.apis.io/equifax/lifecycle/equifax-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/equifax-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/equifax/lifecycle/equifax-lifecycle.yml
  title: ''
  type: Deprecation
  url: lifecycle/equifax-lifecycle.yml
- group: operate
  href: https://artifacts.apis.io/equifax/changelog/equifax-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/equifax-changelog.yml
- group: design
  href: https://artifacts.apis.io/equifax/conformance/equifax-conformance.yml
  title: ''
  type: Conformance
  url: conformance/equifax-conformance.yml
- group: auth
  href: https://artifacts.apis.io/equifax/conformance/equifax-conformance.yml
  title: ''
  type: Compliance
  url: conformance/equifax-conformance.yml
- group: auth
  href: https://artifacts.apis.io/equifax/security/equifax-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/equifax-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/equifax/security/equifax-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/equifax-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/equifax/security/equifax-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/equifax-trust-center.yml
- group: commercial
  href: https://artifacts.apis.io/equifax/plans/equifax-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/equifax-plans-pricing.yml
- group: commercial
  href: https://artifacts.apis.io/equifax/finops/equifax-finops.yml
  title: ''
  type: FinOps
  url: finops/equifax-finops.yml
- group: commercial
  href: https://artifacts.apis.io/equifax/terms/equifax-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/equifax-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/equifax/privacy/equifax-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/equifax-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/equifax/compliance/equifax-compliance.yml
  title: ''
  type: Attestations
  url: compliance/equifax-compliance.yml
- group: other
  href: https://artifacts.apis.io/equifax/eligibility/equifax-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/equifax-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/equifax/ai-preferences/equifax-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/equifax-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/equifax/data-license/equifax-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/equifax-data-license.yml
created: '2025-02-24'
description: Equifax is a consumer credit reporting agency that collects and aggregates information on individuals' credit history, including borrowing and repayment habits. This information is used by lenders and creditors to assess creditworthiness and make decisions about extending credit. Equifax also offers identity theft protection, credit monitoring, and fraud detection services, plus analytics and consulting offerings to help businesses manage risk.
finops:
- has_sources: true
  method: derived
  name: Equifax Finops
  primary_unit: ''
  service_category: ''
  slug: equifax-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/equifax.png
layout: provider
modified: '2026-09-06'
name: Equifax
nav: Providers
network: true
overview: 'Equifax is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Credit, Credit History, Credit Reporting, Identity, and Fraud Prevention.


  Equifax''s developer surface includes engineering blog, signup flow, support, changelog, and 27 more developer resources.'
plans:
- name: Equifax Plans Pricing
  plan_count: 0
  slug: equifax-plans-pricing
press:
- date: ''
  title: Driving AI Innovation | Equifax
  url: https://www.equifax.com/about-equifax/ai/
- date: ''
  title: Explainability and Artificial Intelligence
  url: https://www.equifax.com/newsroom/all-news/-/story/explainability-and-artificial-intelligence/
- date: ''
  title: Equifax Secures 27 New Patents in the Second Half of 2025
  url: https://investor.equifax.com/news-events/press-releases/detail/1384/equifax-secures-27-new-patents-in-the-second-half-of-2025
- date: ''
  title: Newsroom
  url: https://www.equifax.com/newsroom/
- date: ''
  title: Equifax Releases 2025 Security Annual Report
  url: https://www.prnewswire.com/news-releases/equifax-releases-2025-security-annual-report-302716637.html
random_paper: 35
rate_limits:
- limit_count: 3
  name: Equifax Rate Limits
  slug: equifax-rate-limits
scopes:
- name: Equifax Scopes
  scope_count: 0
  slug: equifax-scopes
  summary_line: OAuth 2.0 · no documented scopes
score:
  band: developing
  composite: 46.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 4.45
      facet: regulatory
      mean: 15.1
      score: 44.8
      weight: 0.15
    base: 42.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 46.8
  coverage:
    artifact_dirs: 32
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 59.6
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 62.8
    discoverability: 73.2
    operational_transparency: 64.3
  previous_composite: 46.8
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 44.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/equifax/equifax-2026-06-20T180803.png
security:
- kind: authentication
  name: Equifax Authentication
  slug: equifax-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Equifax Domain Security
  slug: equifax-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Equifax Vulnerability Disclosure
  slug: equifax-vulnerability-disclosure
  summary_line: Hackerone · contact published
- kind: trust-center
  name: Equifax Trust Center
  slug: equifax-trust-center
  summary_line: FedRAMP, NIST Cybersecurity Framework (CSF), third-party certifications and authorizations (aggregate)
slug: equifax
tags:
- Credit
- Credit History
- Credit Reporting
- Identity
- Fraud Prevention
- Fortune 1000
website: https://www.equifax.com/
---
