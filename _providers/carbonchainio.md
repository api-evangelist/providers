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
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.carbonchain.com/privacy-policy
- group: auth
  title: ''
  type: Compliance
  url: https://www.carbonchain.com/security
- group: design
  href: https://artifacts.apis.io/carbonchainio/conformance/carbonchainio-conformance.yml
  title: ''
  type: Conformance
  url: conformance/carbonchainio-conformance.yml
- group: other
  href: https://artifacts.apis.io/carbonchainio/hosts/carbonchainio-hosts.yml
  title: ''
  type: Hosts
  url: hosts/carbonchainio-hosts.yml
- group: other
  href: https://artifacts.apis.io/carbonchainio/vendors/carbonchainio-vendors.yml
  title: ''
  type: Vendors
  url: vendors/carbonchainio-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://www.carbonchain.com/security
- group: company
  title: ''
  type: Newsroom
  url: https://www.carbonchain.com/news
- group: start
  title: ''
  type: GettingStarted
  url: https://www.carbonchain.com/faq-onboarding
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/carbonchain
- group: auth
  href: https://artifacts.apis.io/carbonchainio/security/carbonchainio-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/carbonchainio-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/carbonchainio/security/carbonchainio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/carbonchainio-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.carbonchain.com
- group: operate
  title: ''
  type: Support
  url: https://www.carbonchain.com/contact-us
- group: company
  title: ''
  type: Blog
  url: https://www.carbonchain.com/blog
- group: start
  title: ''
  type: SignUp
  url: https://www.carbonchain.com/cbam/signup
- group: build
  title: ''
  type: Postman
  url: https://www.postman.com/carbonchain/workspace
- group: other
  href: https://artifacts.apis.io/carbonchainio/privacy/carbonchainio-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/carbonchainio-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/carbonchainio/compliance/carbonchainio-compliance.yml
  title: ''
  type: Attestations
  url: compliance/carbonchainio-compliance.yml
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: 200
    url: https://www.carbonchain.com
  - status: 403
    url: https://equityzen.com/company/carbonchainio
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-07'
description: CarbonChain provides a carbon accounting platform for supply chain emissions, offering tools for tracking, reporting, and reducing carbon footprints across industries. The service integrates with ERP and trading systems, supports CBAM compliance, and delivers detailed emissions data to help companies meet sustainability goals and financing requirements.
image: https://cdn.prod.website-files.com/64e7434965d4aee07569d277/650defc3fd884acf66f96186_OG%20Option%202.png
layout: provider
modified: '2026-10-07'
name: Carbonchainio
nav: Providers
network: true
overview: 'Carbonchainio is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Carbon Accounting, Supply Chain, Sustainability, Emissions, and CBAM.


  Carbonchainio''s developer surface includes getting-started guide, support, engineering blog, signup flow, and 14 more developer resources.'
random_paper: 0
score:
  band: emerging
  composite: 17.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.84
      facet: regulatory
      mean: 15.1
      score: 20.7
      weight: 0.15
    base: 16.4
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.24
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 50.0
    operational_transparency: 14.3
  previous_composite: 17.2
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/carbonchainio/carbonchainio-2026-11-03T123256.png
security:
- kind: domain-security
  name: Carbonchainio Domain Security
  slug: carbonchainio-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Carbonchainio Trust Center
  slug: carbonchainio-trust-center
  summary_line: SOC 2, ISO 27001
slug: carbonchainio
tags:
- Carbon Accounting
- Supply Chain
- Sustainability
- Emissions
- CBAM
website: https://www.carbonchain.com
---
