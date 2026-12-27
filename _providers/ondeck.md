---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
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
  score: 2.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: 'REST API providing partner access to OnDeck''s small business lending platform, supporting credit pre-qualifications, loan application submission, business health score retrieval via the OnDeck Score, '
  name: OnDeck Lending API
  slug: ondeck-lending-api
artifact_total: 6
common:
- group: commercial
  href: https://artifacts.apis.io/ondeck/finops/ondeck-finops.yml
  title: ''
  type: FinOps
  url: finops/ondeck-finops.yml
- group: operate
  href: https://artifacts.apis.io/ondeck/rate-limits/ondeck-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/ondeck-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/ondeck/plans/ondeck-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/ondeck-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/ondeck/hosts/ondeck-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/ondeck-hosts.yml
- group: build
  href: https://artifacts.apis.io/ondeck/integrations/ondeck-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/ondeck-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/ondeck/vendors/ondeck-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/ondeck-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://www.ondeck.com/security-policy
- group: agent
  href: https://artifacts.apis.io/ondeck/llms/ondeck-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ondeck-llms.txt
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.joinodf.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.joinodf.com/privacy-policy
- group: start
  title: ''
  type: SignUp
  url: https://form.fillout.com/t/x2fuWdEqkSus
- group: operate
  title: ''
  type: Support
  url: https://admissions.joinodf.com/
- group: operate
  title: ''
  type: Community
  url: https://community.joinodf.com/
- group: auth
  href: https://artifacts.apis.io/ondeck/security/ondeck-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/ondeck-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/ondeck/security/ondeck-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ondeck-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.ondeck.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.ondeck.com/partner
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/ondeck/
- group: other
  title: ''
  type: X
  url: https://twitter.com/OnDeckCapital/
- group: company
  title: ''
  type: Blog
  url: https://www.ondeck.com/resources
- group: commercial
  title: ''
  type: Pricing
  url: https://www.ondeck.com/partner
- group: commercial
  href: https://artifacts.apis.io/ondeck/terms/ondeck-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/ondeck-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/ondeck/privacy/ondeck-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/ondeck-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/ondeck/eligibility/ondeck-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/ondeck-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/ondeck/ai-preferences/ondeck-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/ondeck-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/ondeck/data-license/ondeck-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/ondeck-data-license.yml
created: '2026-06-13'
description: OnDeck is a small business lending platform that provides partner APIs for submitting loan applications, checking business health scores via the OnDeck Score, managing loan products including term loans and lines of credit, and processing repayments. The API enables banks, brokers, and online service providers to embed OnDeck lending capabilities directly into their own platforms through credit pre-qualification, pre-approval, and full loan application submission workflows. OnDeck is an Enova International brand serving 185,000+ small businesses with $25 billion+ in capital delivered.
finops:
- has_sources: false
  method: generated
  name: OnDeck Finops
  primary_unit: ''
  service_category: ''
  slug: ondeck-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ondeck.png
layout: provider
modified: '2026-06-13'
name: OnDeck
nav: Providers
network: true
overview: 'OnDeck is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Small Business Lending, Fintech, Loans, Credit Scoring, and Business Health.


  OnDeck''s developer surface includes signup flow, support, documentation, engineering blog, pricing, and 21 more developer resources.'
plans:
- name: OnDeck Plans Pricing
  plan_count: 1
  slug: ondeck-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 1
  name: OnDeck Rate Limits
  slug: ondeck-rate-limits
score:
  band: emerging
  composite: 24.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.69
      facet: regulatory
      mean: 12.1
      score: 16.7
      weight: 0.15
    base: 23.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 24.19
  coverage:
    artifact_dirs: 21
    catalog_earned: 41.0
    catalog_earned_first_party: 0.0
    catalog_gap: 74.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 55.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 73.2
    operational_transparency: 14.3
  previous_composite: 24.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 16.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ondeck/ondeck-2026-06-20T190706.png
security:
- kind: domain-security
  name: OnDeck Domain Security
  slug: ondeck-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: OnDeck Vulnerability Disclosure
  slug: ondeck-vulnerability-disclosure
  summary_line: Hackerone
slug: ondeck
tags:
- Small Business Lending
- Fintech
- Loans
- Credit Scoring
- Business Health
- Term Loans
- Line of Credit
- Loan Origination
website: https://www.ondeck.com/
---
