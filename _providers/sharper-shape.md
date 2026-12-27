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
- group: other
  href: https://artifacts.apis.io/sharper-shape/hosts/sharper-shape-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/sharper-shape-hosts.yml
- group: other
  href: https://artifacts.apis.io/sharper-shape/vendors/sharper-shape-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/sharper-shape-vendors.yml
- group: build
  href: https://artifacts.apis.io/sharper-shape/packages/sharper-shape-packages.yml
  title: ''
  type: SDKs
  url: packages/sharper-shape-packages.yml
- group: build
  href: https://artifacts.apis.io/sharper-shape/packages/sharper-shape-packages.yml
  title: ''
  type: Packages
  url: packages/sharper-shape-packages.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.sharpershape.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sharpershape.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sharpershape.com/legal/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://sharpershape.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/SharperShape
- group: auth
  href: https://artifacts.apis.io/sharper-shape/security/sharper-shape-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sharper-shape-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sharpershape.com/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://sharpershape.com/
  - status: 200
    url: https://www.nasdaqprivatemarket.com/
  reason: no-developer-program
  state: none
created: '2026-12-21'
description: Sharper Shape builds Living Digital Twin (LDT) software for power transmission and distribution utilities, enabling risk management and operational efficiency through AI‑powered visualizations and data integration. Their CORE platform offers predictive asset management, vegetation management, and LiDAR insights, delivered via a SaaS model. The company serves utility operators and drone service providers, helping transform complex infrastructure data into actionable insights for safer, more reliable powerline management.
image: https://sharpershape.com/wp-content/uploads/2023/04/SS-globe-transparent.png
layout: provider
modified: '2026-12-21'
name: Sharper Shape
nav: Providers
network: true
overview: 'Sharper Shape is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Energy, Utilities, Artificial Intelligence, Digital Twin, and Software-as-a-Service.


  Sharper Shape''s developer surface includes engineering blog and 10 more developer resources.'
random_paper: 11
score:
  band: emerging
  composite: 11.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.28
      facet: regulatory
      mean: 13.2
      score: 11.3
      weight: 0.15
    base: 11.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.7
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 48.2
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 11.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Sharper Shape Domain Security
  slug: sharper-shape-domain-security
  summary_line: TLSv1.3 · DMARC
slug: sharper-shape
tags:
- Energy
- Utilities
- Artificial Intelligence
- Digital Twin
- Software-as-a-Service
website: https://sharpershape.com/
---
