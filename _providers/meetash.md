---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - rate-limits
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
api_count: 0
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/meetash/plans/meetash-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/meetash-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/meetash/rate-limits/meetash-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/meetash-rate-limits.yml
- group: auth
  href: https://artifacts.apis.io/meetash/security/meetash-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/meetash-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.poweredbyash.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.ashwellness.io
- group: company
  title: ''
  type: Blog
  url: https://www.poweredbyash.com/blog
- group: operate
  title: ''
  type: Support
  url: https://www.poweredbyash.com/contact-us
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.poweredbyash.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.poweredbyash.com/privacy-policy
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.poweredbyash.com
- group: auth
  title: ''
  type: Compliance
  url: https://trust.poweredbyash.com
- group: design
  href: https://artifacts.apis.io/meetash/conformance/meetash-conformance.yml
  title: ''
  type: Conformance
  url: conformance/meetash-conformance.yml
- group: design
  href: https://artifacts.apis.io/meetash/lifecycle/meetash-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/meetash-lifecycle.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://status.ashwellness.io
- group: agent
  href: https://artifacts.apis.io/meetash/llms/meetash-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/meetash-llms.txt
- group: commercial
  href: https://artifacts.apis.io/meetash/terms/meetash-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/meetash-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/meetash/privacy/meetash-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/meetash-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/meetash/compliance/meetash-compliance.yml
  title: ''
  type: Attestations
  url: compliance/meetash-compliance.yml
- group: other
  href: https://artifacts.apis.io/meetash/eligibility/meetash-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/meetash-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/meetash/ai-preferences/meetash-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/meetash-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/meetash/data-license/meetash-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/meetash-data-license.yml
coverage:
  checked: '2026-08-15'
  detail: 'Ash markets a "developer-friendly REST API" on its FAQ and platform pages, but its entire developer surface — docs.ashwellness.io, a ReadMe hub — is in password-protected mode: every path 302s to /password?redirect=<path> and the host''s robots.txt is "User-agent: * / Disallow: /", so no reference, no OpenAPI, no auth page and no rate-limit or pricing detail is publicly readable and the only way in is the contact-sales form.'
  evidence:
  - status: 302
    url: https://docs.ashwellness.io/
  - status: 302
    url: https://docs.ashwellness.io/reference
  - status: 200
    url: https://docs.ashwellness.io/robots.txt
  - status: 200
    url: https://www.poweredbyash.com/frequently-asked-questions
  reason: partner-login
  state: gated
created: '2026-07-17'
description: Ash (MeetAsh / Ash Wellness) is a New York-based health technology company, founded in 2019, that powers white-label at-home health testing programs for health plans, digital health companies, and public health organizations. Through a single, developer-friendly REST API integration, partners can trigger test kits, manage shipping logistics, and securely transmit results back into an EHR or patient portal across a national network of CLIA- and CAP-certified laboratories. Ash offers 120+ at-home diagnostic panels (hormone, cancer, allergy, STI, chronic condition, and infectious-disease testing with self-collected blood, stool, urine, saliva, and swab samples), care-gap-closure programs for HEDIS measures, kitting and fulfillment, physician-of-record services, and real-time reporting dashboards. The platform is fully HIPAA compliant and SOC 2 Type II certified, with enterprise-grade encryption protecting PHI. Surfaced as a 500 Global portfolio company and enriched into the API
  Evangelist network; the developer documentation is partner-gated (password protected).
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/meetash.png
layout: provider
modified: '2026-08-15'
name: MeetAsh
nav: Providers
network: true
overview: 'MeetAsh is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Health, Healthcare, Diagnostics, and At-Home Testing.


  MeetAsh''s developer surface includes documentation, engineering blog, support, and 18 more developer resources.'
plans:
- name: MeetAsh Plans Pricing
  plan_count: 0
  slug: meetash-plans-pricing
random_paper: 23
rate_limits:
- limit_count: 0
  name: MeetAsh Rate Limits
  slug: meetash-rate-limits
score:
  band: emerging
  composite: 23.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.46
      facet: regulatory
      mean: 12.1
      score: 15.2
      weight: 0.15
    base: 22.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 23.09
  coverage:
    artifact_dirs: 18
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 48.9
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 55.4
    operational_transparency: 14.3
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 23.1
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Health
    regime_id: health
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/meetash/meetash-2026-08-07T172422.png
security:
- kind: domain-security
  name: MeetAsh Domain Security
  slug: meetash-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: MeetAsh Trust Center
  slug: meetash-trust-center
  summary_line: HIPAA, SOC 2 Type II, CLIA, CAP
slug: meetash
tags:
- Company
- Health
- Healthcare
- Diagnostics
- At-Home Testing
- Lab Testing
- Digital Health
- Telehealth
- HIPAA
website: https://www.poweredbyash.com
---
