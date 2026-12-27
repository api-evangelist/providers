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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: company
  title: ''
  type: Website
  url: https://plumery.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.plumery.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://developer.plumery.com
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/plumery
- group: auth
  title: ''
  type: Compliance
  url: https://plumery.com/security-compliance/
- group: auth
  href: https://artifacts.apis.io/plumery/security/plumery-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/plumery-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/plumery/security/plumery-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/plumery-domain-security.yml
- group: other
  href: https://artifacts.apis.io/plumery/compliance/plumery-compliance.yml
  title: ''
  type: Attestations
  url: compliance/plumery-compliance.yml
created: '2026-07-17'
description: Plumery is an Amsterdam, Netherlands-based fintech that provides a headless, mobile-first digital banking engagement platform it markets as the "Digital Success Fabric" — a "Digital Engagement Platform for Banks." It lets banks, credit unions, and financial institutions build and launch branded mobile and web banking experiences on top of their existing core banking systems, delivered to engineering teams as an API-first, composable platform with SDKs and developer documentation (built on the Stainless docs/SDK toolchain). Plumery maintains a public GitHub organization of supporting engineering tooling and publishes a security & compliance program (SOC 2, ISO 27001). The company is backed by QED Investors and Seedcamp.
image: https://plumery.com/wp-content/uploads/2025/01/Profile-Photo-1.jpg
layout: provider
modified: '2026-07-20'
name: Plumery
nav: Providers
network: true
overview: 'Plumery is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Banking, Digital Banking, and Financial Services.


  Plumery''s developer surface includes documentation and 7 more developer resources.'
random_paper: 22
score:
  band: minimal
  composite: 9.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.95
      facet: regulatory
      mean: 20.4
      score: 7.4
      weight: 0.15
    base: 11.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.47
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 55.4
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - netherlands
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - benelux
    - europe
  previous_composite: 9.5
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 7.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/plumery/plumery-2026-09-02T151540.png
security:
- kind: domain-security
  name: Plumery Domain Security
  slug: plumery-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Plumery Trust Center
  slug: plumery-trust-center
  summary_line: SOC 2, ISO 27001
slug: plumery
tags:
- Company
- Fintech
- Banking
- Digital Banking
- Financial Services
- Mobile Banking
- Platform
- Netherlands
website: https://plumery.com
---
