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
api_count: 1
apis:
- description: The Kurtosys API platform provides web services for managing data models, properties, data loading, search, and retrieval of fund and share class information.
  name: Kurtosys API
  slug: kurtosys-api
artifact_total: 3
common:
- group: auth
  title: ''
  type: Compliance
  url: https://trust.kurtosys.com/
- group: agent
  href: https://artifacts.apis.io/kurtosys/well-known/kurtosys-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kurtosys-well-known.yml
- group: other
  href: https://artifacts.apis.io/kurtosys/hosts/kurtosys-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kurtosys-hosts.yml
- group: other
  href: https://artifacts.apis.io/kurtosys/vendors/kurtosys-vendors.yml
  title: ''
  type: Vendors
  url: vendors/kurtosys-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.kurtosys.com/press
- group: auth
  href: https://artifacts.apis.io/kurtosys/security/kurtosys-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/kurtosys-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/kurtosys/security/kurtosys-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kurtosys-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://kurtosys.com
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.kurtosys.com/api-documentation/
- group: docs
  title: ''
  type: Documentation
  url: https://www.kurtosys.com/api-documentation/
- group: docs
  title: ''
  type: APIReference
  url: https://www.kurtosys.com/api-documentation/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.kurtosys.com/get-a-demo/
- group: operate
  title: ''
  type: Support
  url: https://www.kurtosys.com/support/
- group: operate
  title: ''
  type: Support
  url: https://support.kurtosys.com/
- group: company
  title: ''
  type: Blog
  url: https://www.kurtosys.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/kurtosys
- group: operate
  title: ''
  type: Roadmap
  url: https://www.kurtosys.com/product-release-notes/
- group: start
  title: ''
  type: SignUp
  url: https://www.kurtosys.com/get-a-demo/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.kurtosys.com/kurtosys-terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.kurtosys.com/legal/privacy-policy/
- group: other
  href: https://artifacts.apis.io/kurtosys/privacy/kurtosys-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/kurtosys-privacy-policy.yml
coverage:
  checked: '2026-10-29'
  detail: API documentation requires a login to obtain an authentication token, preventing public access to the API spec.
  evidence:
  - status: 200
    url: https://www.kurtosys.com/api-documentation/
  reason: customer-only-docs
  state: gated
created: '2026-10-29'
description: Kurtosys provides an integrated SaaS platform for automated investment reporting, fund data management, and client portal experiences, enabling financial firms to create compliant fact sheets, dynamic websites, and secure investor portals while leveraging AI-driven insights and regulatory documentation tools. The solution supports fund centres, fund websites, and investor presentations, delivering fast, flawless, and audit‑ready disclosures across multiple asset classes.
image: https://www.kurtosys.com/uploads/2026/08/27fece78385d65b3a3a63c99e18e0e29/kurtosys-donut-frame.svg
layout: provider
modified: '2026-10-29'
name: Kurtosys
nav: Providers
network: true
overview: 'Kurtosys is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Investment Management, Reporting, and Data Platform.


  Kurtosys'' developer surface includes documentation, API reference, getting-started guide, support, engineering blog, signup flow, and 15 more developer resources.'
random_paper: 36
score:
  band: emerging
  composite: 25.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.21
      facet: regulatory
      mean: 15.1
      score: 16.5
      weight: 0.15
    base: 24.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.12
  coverage:
    artifact_dirs: 12
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 44.2
    discoverability: 58.9
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 25.1
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kurtosys/kurtosys-2026-11-03T134602.png
security:
- kind: domain-security
  name: Kurtosys Domain Security
  slug: kurtosys-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Kurtosys Trust Center
  slug: kurtosys-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
slug: kurtosys
tags:
- Company
- Fintech
- Investment Management
- Reporting
- Data Platform
- Software-as-a-Service
website: https://kurtosys.com
---
