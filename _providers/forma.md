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
- group: auth
  href: https://artifacts.apis.io/forma/security/forma-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/forma-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/forma/security/forma-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/forma-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/forma/security/forma-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/forma-trust-center.yml
- group: company
  title: ''
  type: Website
  url: https://www.joinforma.com
- group: auth
  title: ''
  type: Security
  url: https://www.joinforma.com/legal/security
- group: auth
  title: ''
  type: Compliance
  url: https://www.joinforma.com/platform/security
- group: auth
  title: ''
  type: Trust
  url: https://trust.joinforma.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.joinforma.com/
- group: company
  title: ''
  type: Blog
  url: https://www.joinforma.com/blog
- group: operate
  title: ''
  type: Support
  url: https://support.joinforma.com/
- group: start
  title: ''
  type: Login
  url: https://client.joinforma.com/login
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.joinforma.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.joinforma.com/legal/privacy-policy
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/joinforma
- group: commercial
  href: https://artifacts.apis.io/forma/terms/forma-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/forma-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/forma/privacy/forma-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/forma-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/forma/compliance/forma-compliance.yml
  title: ''
  type: Attestations
  url: compliance/forma-compliance.yml
- group: other
  href: https://artifacts.apis.io/forma/eligibility/forma-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/forma-eligibility.yml
created: '2026-07-17'
description: Forma is a flexible employee benefits platform, founded in 2017, that lets companies design, customize, and scale employee spending accounts from a single system. Employers select from a suite of Lifestyle Spending Accounts (LSA), Health Spending Accounts (HSA), Health Reimbursement Arrangements (HRA), and Flexible Spending Accounts (FSA), and employees access benefits through the Forma Store, the Forma Visa Card, or reimbursement claims. Forma connects to employer systems through 40+ HRIS and payroll integrations (Workday, ADP, UKG, Paylocity), SCIM provisioning, SAML2 SSO, and file feeds. Forma does not publish a public developer REST API; its technical surface is HRIS/SSO/SCIM integration and its trust posture (SOC 2 Type 2, HIPAA, GDPR). Backed by Emergence Capital, Ribbit Capital, and Uncork Capital.
image: https://cdn.prod.website-files.com/61fcf661d5fa0f6756473fea/62037846b95bd26645cb438c_Forma%20Logo%20Svg.svg
layout: provider
modified: '2026-07-19'
name: Forma
nav: Providers
network: true
overview: 'Forma is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Human Resources, Employee Benefits, Lifestyle Spending Accounts, and Flexible Spending Accounts.


  Forma''s developer surface includes engineering blog, support, and 16 more developer resources.'
random_paper: 13
score:
  band: emerging
  composite: 20.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.52
      facet: regulatory
      mean: 12.1
      score: 22.2
      weight: 0.15
    base: 19.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.92
  coverage:
    artifact_dirs: 11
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
    discoverability: 48.2
    operational_transparency: 26.2
  previous_composite: 20.9
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 22.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/forma/forma-2026-07-25T214946.png
security:
- kind: domain-security
  name: Forma Domain Security
  slug: forma-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Forma Vulnerability Disclosure
  slug: forma-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Forma Trust Center
  slug: forma-trust-center
  summary_line: SOC 2 Type 2, HIPAA, GDPR
slug: forma
tags:
- Company
- Human Resources
- Employee Benefits
- Lifestyle Spending Accounts
- Flexible Spending Accounts
- Health Benefits
- HRIS Integration
- SCIM
website: https://www.joinforma.com
---
