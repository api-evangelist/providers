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
  type: Website
  url: https://lanterncare.com/
- group: company
  title: ''
  type: About
  url: https://lanterncare.com/about-us/
- group: company
  title: ''
  type: Blog
  url: https://lanterncare.com/blog/
- group: company
  title: ''
  type: BlogRSS
  url: https://lanterncare.com/blog/feed/
- group: company
  title: ''
  type: Press
  url: https://lanterncare.com/press/
- group: operate
  title: ''
  type: Support
  url: https://lanterncare.com/contact-us/
- group: start
  title: ''
  type: Login
  url: https://my.lanterncare.com/
- group: company
  title: ''
  type: Careers
  url: https://lanterncare.com/about-us/careers/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://lanterncare.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://lanterncare.com/privacy-policy/
- group: auth
  href: https://artifacts.apis.io/lantern/security/lantern-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/lantern-trust-center.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/LanternCare
- group: auth
  href: https://artifacts.apis.io/lantern/security/lantern-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lantern-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/lantern/llms/lantern-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/lantern-llms.txt
- group: commercial
  href: https://artifacts.apis.io/lantern/terms/lantern-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/lantern-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/lantern/privacy/lantern-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/lantern-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/lantern/eligibility/lantern-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/lantern-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/lantern/data-license/lantern-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/lantern-data-license.yml
created: '2026-07-17'
description: Lantern (legal entity Employer Direct Healthcare, LLC dba Lantern Specialty Care) is a US specialty care platform that connects members with high-quality, lower-cost care for surgery, cancer and infusion therapy — the complex, high-cost episodes that account for roughly half of healthcare spending. Founded in 2011 as SurgeryPlus and later expanded into cancer and infusion care, Lantern sells to employers, public-sector employers, labor union trusts, health plans and benefits consultants, pairing a hand-selected "Network of Excellence" of specialists with dedicated care teams that navigate a member end to end through a treatment journey. Lantern is backed by Insight Partners. As of this enrichment pass Lantern publishes no public developer program, API documentation, machine-readable specification, SDKs or discovery surface — this profile captures its public company, trust and security posture only.
image: https://lanterncare.com/wp-content/uploads/2025/03/Site-Image.jpg
layout: provider
modified: '2026-07-19'
name: Lantern
nav: Providers
network: true
overview: 'Lantern is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Healthcare, Health Benefits, Specialty Care, and Surgery.


  Lantern''s developer surface includes engineering blog, support, and 16 more developer resources.'
random_paper: 36
score:
  band: emerging
  composite: 17.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.05
      facet: regulatory
      mean: 12.1
      score: 12.4
      weight: 0.15
    base: 17.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.14
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 57.1
    operational_transparency: 4.8
  previous_composite: 17.1
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lantern/lantern-2026-07-25T224520.png
security:
- kind: domain-security
  name: Lantern Domain Security
  slug: lantern-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Lantern Trust Center
  slug: lantern-trust-center
  summary_line: trust center published
slug: lantern
tags:
- Company
- Healthcare
- Health Benefits
- Specialty Care
- Surgery
- Oncology
- Employee Benefits
- Care Navigation
website: https://lanterncare.com/
---
