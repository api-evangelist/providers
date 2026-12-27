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
- group: company
  title: ''
  type: Website
  url: https://www.ushphealth.com/
- group: company
  title: ''
  type: About
  url: https://www.ushphealth.com/about-us
- group: operate
  title: ''
  type: Support
  url: https://www.ushphealth.com/contact
- group: company
  title: ''
  type: Careers
  url: https://www.ushphealth.com/careers
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ushphealth.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ushphealth.com/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/us-health-partners/
- group: auth
  href: https://artifacts.apis.io/us-health-partners-llc/security/us-health-partners-llc-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/us-health-partners-llc-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/us-health-partners-llc/well-known/us-health-partners-llc-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/us-health-partners-llc-well-known.yml
- group: agent
  href: https://artifacts.apis.io/us-health-partners-llc/llms/us-health-partners-llc-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/us-health-partners-llc-llms.txt
- group: commercial
  href: https://artifacts.apis.io/us-health-partners-llc/terms/us-health-partners-llc-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/us-health-partners-llc-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/us-health-partners-llc/privacy/us-health-partners-llc-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/us-health-partners-llc-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/us-health-partners-llc/eligibility/us-health-partners-llc-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/us-health-partners-llc-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/us-health-partners-llc/ai-preferences/us-health-partners-llc-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/us-health-partners-llc-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/us-health-partners-llc/data-license/us-health-partners-llc-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/us-health-partners-llc-data-license.yml
created: '2026-07-17'
description: US Health Partners (USHP) is a physician-led national cardiovascular care network headquartered in Rockville, Maryland. USHP partners with independent cardiology practices across the country, providing management support, clinical governance, and technology while practices remain independent — reporting roughly 800 team members, 525K patients, and 30 locations. The company is backed by Bessemer Venture Partners, Summit Partners, and Silversmith Capital Partners. USHP publishes no public developer portal or API surface as of July 2026.
image: https://cdn.prod.website-files.com/650945f38bc322ab5b6c0159/650a79163a58ca2491900530_logo%20(3).png
layout: provider
modified: '2026-07-21'
name: US Health Partners
nav: Providers
network: true
overview: 'US Health Partners is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Cardiology, Cardiovascular Care, and Physician Network.


  US Health Partners'' developer surface includes support and 14 more developer resources.'
random_paper: 31
score:
  band: emerging
  composite: 12.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 12.1
      score: 8.7
      weight: 0.15
    base: 12.86
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.35
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 55.4
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
  previous_composite: 12.4
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/us-health-partners-llc/us-health-partners-llc-2026-09-02T165221.png
security:
- kind: domain-security
  name: US Health Partners Domain Security
  slug: us-health-partners-llc-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: us-health-partners-llc
tags:
- Company
- Healthcare
- Cardiology
- Cardiovascular Care
- Physician Network
- Medical Practices
website: https://www.ushphealth.com/
---
