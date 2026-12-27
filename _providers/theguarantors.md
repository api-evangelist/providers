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
api_count: 1
apis:
- description: Partner integration API that enables property management systems and screening providers to embed TheGuarantors Lease Guarantee directly into their rental application and leasing workflow. Supports em
  name: TheGuarantors Lease Guarantee API
  slug: theguarantors-lease-guarantee-api
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://www.theguarantors.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.theguarantors.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.theguarantors.com/
- group: docs
  title: ''
  type: APIReference
  url: https://docs.theguarantors.com/
- group: company
  title: ''
  type: Blog
  url: https://www.theguarantors.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.theguarantors.com/contact-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.theguarantors.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.theguarantors.com/privacy
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.theguarantors.com/
- group: auth
  href: https://artifacts.apis.io/theguarantors/security/theguarantors-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/theguarantors-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/theguarantors/well-known/theguarantors-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/theguarantors-well-known.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/the-guarantors
- group: company
  title: ''
  type: Twitter
  url: https://x.com/The_Guarantors
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/TheGuarantors
- group: commercial
  href: https://artifacts.apis.io/theguarantors/terms/theguarantors-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/theguarantors-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/theguarantors/privacy/theguarantors-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/theguarantors-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/theguarantors/compliance/theguarantors-compliance.yml
  title: ''
  type: Attestations
  url: compliance/theguarantors-compliance.yml
- group: other
  href: https://artifacts.apis.io/theguarantors/eligibility/theguarantors-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/theguarantors-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/theguarantors/ai-preferences/theguarantors-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/theguarantors-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/theguarantors/data-license/theguarantors-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/theguarantors-data-license.yml
created: '2026-07-17'
description: 'TheGuarantors is a fintech company redefining access for renters and risk mitigation for multifamily owner-operators. Its products include a Lease Guarantee and Zero-Gap Renters Insurance: the Lease Guarantee helps renters get approved for a home even when they do not fit traditional landlord requirements, while giving owner-operators coverage against defaults, damages, vacancy, and no-shows, and Zero-Gap Renters Insurance combines a traditional HO4 policy with always-on digital compliance and a tenant liability waiver. TheGuarantors exposes a partner Lease Guarantee API that lets property management systems and screening providers embed the Lease Guarantee directly into rental application and leasing workflows, with programmatic coverage invitations, real-time status updates via API endpoints and webhooks, and rules-based engagement configuration. API documentation is hosted on Stoplight at docs.theguarantors.com and access is granted to integration partners.'
image: https://theguarantors.com/images/theguarantors-logo.svg
layout: provider
modified: '2026-07-21'
name: TheGuarantors
nav: Providers
network: true
overview: 'TheGuarantors is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Financial Services, Fintech, Insurance, and Real Estate.


  TheGuarantors'' developer surface includes documentation, API reference, engineering blog, support, and 16 more developer resources.'
random_paper: 15
score:
  band: emerging
  composite: 21.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.57
      facet: regulatory
      mean: 16.6
      score: 12.8
      weight: 0.15
    base: 21.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.08
  coverage:
    artifact_dirs: 11
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 32.6
    discoverability: 66.1
    operational_transparency: 0.0
  previous_composite: 21.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 12.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/theguarantors/theguarantors-2026-09-02T163433.png
security:
- kind: domain-security
  name: TheGuarantors Domain Security
  slug: theguarantors-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: theguarantors
tags:
- Company
- Financial Services
- Fintech
- Insurance
- Real Estate
- Rentals
- PropTech
- Lease Guarantee
- Renters Insurance
website: https://www.theguarantors.com/
---
