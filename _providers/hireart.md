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
  type: BlogRSS
  url: https://www.hireart.com/blog/rss.xml
- group: auth
  href: https://artifacts.apis.io/hireart/security/hireart-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/hireart-trust-center.yml
- group: auth
  title: ''
  type: Compliance
  url: https://www.hireart.com/compliance
- group: company
  title: ''
  type: Website
  url: https://www.hireart.com/
- group: company
  title: ''
  type: Blog
  url: https://www.hireart.com/blog
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.hireart.com/product-updates
- group: operate
  title: ''
  type: Support
  url: https://www.hireart.com/help
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.hireart.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.hireart.com/privacy-policy
- group: auth
  href: https://artifacts.apis.io/hireart/security/hireart-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hireart-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/hireart/llms/hireart-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hireart-llms.txt
- group: commercial
  href: https://artifacts.apis.io/hireart/terms/hireart-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/hireart-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/hireart/privacy/hireart-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/hireart-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/hireart/eligibility/hireart-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/hireart-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/hireart/ai-preferences/hireart-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/hireart-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/hireart/data-license/hireart-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/hireart-data-license.yml
created: '2026-07-17'
description: HireArt is a workforce management platform that helps enterprises source, employ, and manage their contingent workforce - contract workers, freelancers, and staffing vendors - through a single self-serve system. Its products span Employer of Record (EOR), on-demand sourcing and recruitment, a Vendor Management System (VMS), worker classification and compliance (1099 vs. W-2 with indemnification), program management, and freelancer management. Customers include Toyota Research Institute, Zoox, Via, Scale AI, Dropbox, Meta Quest, Carta, and Rover. HireArt was surfaced as a portfolio company of a16z and added to the API Evangelist network; it does not publish a public developer API, developer portal, or API documentation at this time.
image: https://cdn.prod.website-files.com/63f29b56cdf34e4836b59fda/6421b5e61f5e5584926c98a5_HireArt.com%20Image.png
layout: provider
modified: '2026-10-06'
name: HireArt
nav: Providers
network: true
overview: 'HireArt is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Workforce Management, Staffing, Employer of Record, and Vendor Management System.


  HireArt''s developer surface includes engineering blog, changelog, support, and 13 more developer resources.'
random_paper: 31
score:
  band: emerging
  composite: 17.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.68
      facet: regulatory
      mean: 18.8
      score: 14.3
      weight: 0.15
    base: 17.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.06
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 14.3
  previous_composite: 17.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hireart/hireart-2026-07-25T221248.png
security:
- kind: domain-security
  name: HireArt Domain Security
  slug: hireart-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: HireArt Trust Center
  slug: hireart-trust-center
  summary_line: SOC 2, ISO 27001
slug: hireart
tags:
- Company
- Workforce Management
- Staffing
- Employer of Record
- Vendor Management System
- Contingent Workforce
- Recruiting
- Compliance
website: https://www.hireart.com/
---
