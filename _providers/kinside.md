---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  - '{''url'': ''https://kinside.com/'', ''status'': 301, ''note'': ''declared website redirects to https://daycare.urbansitter.com/ — a different registrable domain (kinside.com -> urbansitter.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
  url: https://kinside.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.kinside.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.kinside.com/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://blog.urbansitter.com/
- group: auth
  title: ''
  type: Security
  url: https://www.kinside.com/security
- group: auth
  href: https://artifacts.apis.io/kinside/security/kinside-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/kinside-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/kinside/security/kinside-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kinside-domain-security.yml
- group: commercial
  href: https://artifacts.apis.io/kinside/terms/kinside-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/kinside-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/kinside/privacy/kinside-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/kinside-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/kinside/eligibility/kinside-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/kinside-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/kinside/data-license/kinside-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/kinside-data-license.yml
created: '2026-07-17'
description: Kinside is a modern child care marketplace that connects families with licensed child care providers by surfacing real-time availability across thousands of providers, helping parents find care in minutes rather than months. Beyond the consumer marketplace, Kinside serves child care providers with enrollment and scheduling tools, employers with child care benefit programs, and government agencies seeking community child care supply-and-demand data. Backed by Initialized Capital and Techstars, the company operates alongside UrbanSitter in the family-care benefits space. This profile was added to the API Evangelist network from venture-portfolio discovery; Kinside does not publish a public developer portal or API at this time, so this entry captures its public web, security, and identity surface.
image: https://assets.kinside.com/static/web/the-modern-child-care-marketplace.png
layout: provider
modified: '2026-07-19'
name: Kinside
nav: Providers
network: true
overview: 'Kinside is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Marketplace, Childcare, Family Benefits, and Employee Benefits.


  Kinside''s developer surface includes engineering blog and 10 more developer resources.'
random_paper: 23
score:
  band: emerging
  composite: 13.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.11
      facet: regulatory
      mean: 13.3
      score: 20.7
      weight: 0.15
    base: 12.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.59
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 9.5
  previous_composite: 13.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 20.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kinside/kinside-2026-07-25T223840.png
security:
- kind: domain-security
  name: Kinside Domain Security
  slug: kinside-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Kinside Vulnerability Disclosure
  slug: kinside-vulnerability-disclosure
  summary_line: Hackerone
slug: kinside
tags:
- Company
- Marketplace
- Childcare
- Family Benefits
- Employee Benefits
- Care Marketplace
- Government Data
website: https://kinside.com/
---
