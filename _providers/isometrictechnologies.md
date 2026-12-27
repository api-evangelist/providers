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
- group: commercial
  title: ''
  type: TermsOfService
  url: https://triumph.io/terms-of-service/
- group: operate
  title: ''
  type: Support
  url: https://triumph.io/support/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://triumph.io/privacy-policy/
- group: other
  title: ''
  type: Leadership
  url: https://triumph.io/about-us/leadership/
- group: company
  title: ''
  type: Blog
  url: https://triumph.io/about-us/blog/
- group: other
  href: https://artifacts.apis.io/isometrictechnologies/hosts/isometrictechnologies-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/isometrictechnologies-hosts.yml
- group: other
  href: https://artifacts.apis.io/isometrictechnologies/vendors/isometrictechnologies-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/isometrictechnologies-vendors.yml
- group: auth
  href: https://artifacts.apis.io/isometrictechnologies/security/isometrictechnologies-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/isometrictechnologies-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://iso.io
coverage:
  checked: '2026-12-24'
  detail: Provider docs are public HTML pages without any machine‑readable OpenAPI, AsyncAPI, GraphQL or other contract.
  evidence:
  - status: 200
    url: https://triumph.io/broker/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-04'
description: Triumph Network provides freight‑related payments, banking, factoring, insurance, equipment finance and intelligence services to freight brokers, carriers, shippers and invoice factors. The platform automates invoice processing, centralizes payments and offers access to financing and risk‑mitigation tools. Triumph’s products are offered through TBK Bank and its affiliated insurance and fuel‑card partners.
image: https://triumph.io/api/opengraph-image?image_src=https%3A%2F%2Fstatic.triumph.io%2Fwp-content%2Fuploads%2F2025%2F02%2FTriumph-Graphic-1.png
layout: provider
modified: '2026-12-04'
name: Isometrictechnologies
nav: Providers
network: true
overview: 'Isometrictechnologies is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Payments, Factoring, Freight, Banking, and Insurance.


  Isometrictechnologies'' developer surface includes support, engineering blog, and 7 more developer resources.'
random_paper: 19
score:
  band: minimal
  composite: 8.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.19
      facet: regulatory
      mean: 16.6
      score: 8.7
      weight: 0.15
    base: 9.8
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.62
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 7.9
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 50.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 0.7
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 8.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/isometrictechnologies/isometrictechnologies-2026-12-08T221400.png
security:
- kind: domain-security
  name: Isometrictechnologies Domain Security
  slug: isometrictechnologies-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: isometrictechnologies
tags:
- Payments
- Factoring
- Freight
- Banking
- Insurance
- Equipment Finance
- Intelligence
- Supply Chain Finance
website: https://iso.io
---
