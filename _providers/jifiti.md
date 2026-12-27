---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - finops
  - rate-limits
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
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.3
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: Jifiti's Buy Now Pay Later API enables merchants and lenders to offer split payment and consumer financing options, including one-time loans and revolving lines of credit.
  name: Jifiti Buy Now Pay Later API
  slug: bnpl-api
- description: Jifiti's Embedded Lending API for banks and lenders provides detailed guides and component diagrams to help map lending solutions with the Jifiti platform.
  name: Jifiti Embedded Lending API
  slug: lending-api
artifact_total: 7
common:
- group: auth
  href: https://artifacts.apis.io/jifiti/security/jifiti-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/jifiti-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.jifiti.com/compliance/
- group: design
  href: https://artifacts.apis.io/jifiti/conformance/jifiti-conformance.yml
  title: ''
  type: Conformance
  url: conformance/jifiti-conformance.yml
- group: auth
  href: https://artifacts.apis.io/jifiti/security/jifiti-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/jifiti-domain-security.yml
- group: design
  href: https://artifacts.apis.io/jifiti/lifecycle/jifiti-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/jifiti-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.jifiti.com
- group: commercial
  href: https://artifacts.apis.io/jifiti/plans/jifiti-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/jifiti-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/jifiti/rate-limits/jifiti-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/jifiti-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/jifiti/finops/jifiti-finops.yml
  title: ''
  type: FinOps
  url: finops/jifiti-finops.yml
- group: agent
  href: https://artifacts.apis.io/jifiti/llms/jifiti-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/jifiti-llms.txt
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/jifiti
- group: company
  title: ''
  type: Website
  url: https://www.jifiti.com
- group: start
  title: ''
  type: Portal
  url: https://www.jifiti.com/api/
- group: docs
  title: ''
  type: Documentation
  url: https://www.jifiti.com/api/
- group: operate
  title: ''
  type: Support
  url: https://www.jifiti.com/faq/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.jifiti.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.jifiti.com/privacy-notice/
- group: company
  title: ''
  type: Blog
  url: https://www.jifiti.com/news/feed/
- group: commercial
  href: https://artifacts.apis.io/jifiti/terms/jifiti-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/jifiti-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/jifiti/privacy/jifiti-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/jifiti-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/jifiti/compliance/jifiti-compliance.yml
  title: ''
  type: Attestations
  url: compliance/jifiti-compliance.yml
- group: other
  href: https://artifacts.apis.io/jifiti/eligibility/jifiti-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/jifiti-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/jifiti/data-license/jifiti-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/jifiti-data-license.yml
coverage:
  checked: '2026-08-27'
  detail: Both Jifiti developer hubs are ReadMe.io sites behind a site-wide password — developers.jifiti.com ("CRED API") and lenders.jifiti.com ("jifiti4lenders") 302 every path, including /openapi.json and /llms.txt, to /password?redirect=... — and the only way to the password is a "Developer Access Request" form on www.jifiti.com/api/ that asks for company name and job title before granting one of "API for Lenders", "API for Merchants" or "Lending MCP (Alpha)".
  evidence:
  - status: 302
    url: https://developers.jifiti.com/openapi.json
  - status: 302
    url: https://lenders.jifiti.com/reference
  - status: 403
    url: https://api.jifiti.com/openapi.json
  - status: 200
    url: https://www.jifiti.com/api/
  reason: partner-login
  state: gated
created: '2025-02-24'
description: Through our white-labeled platform, banks and lenders embed their loans at any point of sale, giving merchants access to the most competitive business and consumer loan programs from lenders their customers trust. Jifiti provides a fast, secure, and stable API for embedded lending and Buy Now Pay Later solutions.
finops:
- has_sources: false
  method: generated
  name: Jifiti Finops
  primary_unit: request
  service_category: API
  slug: jifiti-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/jifiti.png
layout: provider
modified: '2026-08-27'
name: Jifiti
nav: Providers
network: true
overview: 'Jifiti is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Banking, Buy Now Pay Later, Embedded Finance, Embedded Lending, and Fintech.


  Jifiti''s developer surface includes developer portal, documentation, support, engineering blog, and 19 more developer resources.'
plans:
- name: Jifiti Plans Pricing
  plan_count: 0
  slug: jifiti-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 0
  name: Jifiti Rate Limits
  slug: jifiti-rate-limits
score:
  band: emerging
  composite: 24.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.9
      facet: regulatory
      mean: 20.4
      score: 14.4
      weight: 0.15
    base: 24.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.05
  coverage:
    artifact_dirs: 20
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 64.3
    operational_transparency: 14.3
  previous_composite: 24.1
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: dora
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 14.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/jifiti/jifiti-2026-06-20T183731.png
security:
- kind: domain-security
  name: Jifiti Domain Security
  slug: jifiti-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: Jifiti Trust Center
  slug: jifiti-trust-center
  summary_line: ISO/IEC 27001, PCI DSS, SOC 1 Type II, SOC 2 Type II, DORA, EU-US Data Privacy Framework (incl. UK Extension), GDPR
slug: jifiti
tags:
- Banking
- Buy Now Pay Later
- Embedded Finance
- Embedded Lending
- Fintech
- Lending
- Payments
- POS Financing
- White Label
website: https://www.jifiti.com
---
