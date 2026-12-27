---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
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
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: documented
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
  score: 5.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: REST API to copy, move, pull, share, and list files across connected storage providers (Amazon S3, Google Drive, Dropbox, Box and more) using the DART acceleration protocol. Bearer API-key auth over h
  name: Byteport API
  slug: byteport-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/byteport/plans/byteport-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/byteport-plans-pricing.yml
- group: company
  title: ''
  type: Blog
  url: https://byteport.com/news
- group: auth
  href: https://artifacts.apis.io/byteport/security/byteport-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/byteport-domain-security.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://docs.byteport.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.byteport.com
- group: docs
  title: ''
  type: APIReference
  url: https://docs.byteport.com/api-reference
- group: company
  title: ''
  type: Website
  url: https://byteport.com
- group: commercial
  title: ''
  type: Pricing
  url: https://byteport.com/pricing
- group: start
  title: ''
  type: SignUp
  url: https://app.byteport.io
- group: start
  title: ''
  type: Login
  url: https://app.byteport.io
- group: commercial
  title: ''
  type: TermsOfService
  url: https://byteport.com/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://byteport.com/legal/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://byteport.com/contact
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/getbyteport
- group: auth
  href: https://artifacts.apis.io/byteport/authentication/byteport-authentication.yml
  title: ''
  type: Authentication
  url: authentication/byteport-authentication.yml
- group: design
  href: https://artifacts.apis.io/byteport/conventions/byteport-conventions.yml
  title: ''
  type: Conventions
  url: conventions/byteport-conventions.yml
- group: design
  href: https://artifacts.apis.io/byteport/errors/byteport-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/byteport-problem-types.yml
- group: design
  href: https://artifacts.apis.io/byteport/lifecycle/byteport-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/byteport-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/byteport/conformance/byteport-conformance.yml
  title: ''
  type: Conformance
  url: conformance/byteport-conformance.yml
- group: agent
  href: https://artifacts.apis.io/byteport/mcp/byteport-mcp.yml
  title: ''
  type: X-MCPServerCandidate
  url: mcp/byteport-mcp.yml
- group: agent
  href: https://artifacts.apis.io/byteport/llms/byteport-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/byteport-llms.txt
- group: commercial
  href: https://artifacts.apis.io/byteport/terms/byteport-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/byteport-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/byteport/privacy/byteport-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/byteport-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/byteport/data-license/byteport-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/byteport-data-license.yml
created: '2026-07-17'
description: Byteport is a San Francisco-based file transfer acceleration company (Y Combinator W2026) that moves large datasets across the internet using DART (Dynamic Accelerated Record Transfer), a proprietary protocol the company reports as typically 10x faster than TCP and up to 1000-1500x faster over unreliable cellular or satellite links. The Byteport API lets developers copy, move, pull, share, and list files across connected storage providers such as Amazon S3, Google Drive, Dropbox, and Box at scales from 1GB to 100TB with zero network configuration, targeting robotics, satellite, AI/ML, SaaS data-distribution, and defense workloads.
image: https://github.com/getbyteport.png
layout: provider
modified: '2026-10-06'
name: Byteport
nav: Providers
network: true
overview: 'Byteport is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, File Transfer, Data Transfer, Acceleration, and Cloud Storage.


  Byteport''s developer surface includes engineering blog, documentation, API reference, pricing, signup flow, support, authentication, and 17 more developer resources.'
plans:
- name: Byteport Plans Pricing
  plan_count: 3
  slug: byteport-plans-pricing
random_paper: 9
score:
  band: thin
  composite: 28.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    base: 28.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.76
  coverage:
    artifact_dirs: 18
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 37.2
    discoverability: 73.2
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-states
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - north-america
  previous_composite: 28.8
  provenance:
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/byteport/byteport-2026-07-25T204142.png
security:
- kind: authentication
  name: Byteport Authentication
  slug: byteport-authentication
  summary_line: apiKey · 2 schemes
- kind: domain-security
  name: Byteport Domain Security
  slug: byteport-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: byteport
tags:
- Company
- File Transfer
- Data Transfer
- Acceleration
- Cloud Storage
- Robotics
- Artificial Intelligence
- Satellite
- Infrastructure
- Y Combinator
website: https://byteport.com
---
