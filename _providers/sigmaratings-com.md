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
  href: https://artifacts.apis.io/sigmaratings-com/hosts/sigmaratings-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sigmaratings-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/sigmaratings-com/vendors/sigmaratings-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sigmaratings-com-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sigma360.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://www.sigma360.com/knowledge/press/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.sigma360.com/
- group: auth
  href: https://artifacts.apis.io/sigmaratings-com/security/sigmaratings-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sigmaratings-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sigmaratings.com/
- group: other
  href: https://artifacts.apis.io/sigmaratings-com/privacy/sigmaratings-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/sigmaratings-com-privacy-policy.yml
coverage:
  checked: '2026-10-24'
  detail: Sigma Ratings developer pages return JavaScript-rendered HTML with no machine-readable API spec.
  evidence:
  - status: 200
    url: https://www.sigma360.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-24'
description: Sigma Ratings, operating as Sigma360, provides an AI‑powered financial crime compliance automation platform that streamlines KYC, AML, and risk management processes. The solution offers real‑time risk coverage, reduces false positives by up to 93%, and integrates with existing financial systems to help institutions meet regulatory requirements efficiently.
image: https://www.sigma360.com/wp-content/uploads/2023/01/logo.png
layout: provider
modified: '2026-10-24'
name: Sigma Ratings
nav: Providers
network: true
overview: 'Sigma Ratings is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Compliance, Artificial Intelligence, and Risk Management.


  Sigma Ratings'' developer surface includes documentation and 7 more developer resources.'
random_paper: 13
score:
  band: minimal
  composite: 7.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.59
      facet: regulatory
      mean: 15.1
      score: 4.5
      weight: 0.15
    base: 9.42
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.83
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 50.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 7.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/sigmaratings-com/sigmaratings-com-2026-11-03T143155.png
security:
- kind: domain-security
  name: Sigma Ratings Domain Security
  slug: sigmaratings-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: sigmaratings-com
tags:
- Company
- Fintech
- Compliance
- Artificial Intelligence
- Risk Management
website: https://sigmaratings.com/
---
