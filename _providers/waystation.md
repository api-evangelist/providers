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
- description: Public API documentation page
  name: Waystation API
  slug: waystation-api
artifact_total: 3
common:
- group: auth
  title: ''
  type: Compliance
  url: https://www.waystationai.com/security/
- group: agent
  href: https://artifacts.apis.io/waystation/llms/waystation-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/waystation-llms.txt
- group: other
  href: https://artifacts.apis.io/waystation/hosts/waystation-hosts.yml
  title: ''
  type: Hosts
  url: hosts/waystation-hosts.yml
- group: other
  href: https://artifacts.apis.io/waystation/vendors/waystation-vendors.yml
  title: ''
  type: Vendors
  url: vendors/waystation-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://www.waystationai.com/security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.waystationai.com/privacy/
- group: company
  title: ''
  type: Blog
  url: https://www.waystationai.com/blog/
- group: auth
  href: https://artifacts.apis.io/waystation/security/waystation-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/waystation-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/waystation/security/waystation-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/waystation-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://waystationai.com/
- group: other
  href: https://artifacts.apis.io/waystation/privacy/waystation-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/waystation-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/waystation/compliance/waystation-compliance.yml
  title: ''
  type: Attestations
  url: compliance/waystation-compliance.yml
coverage:
  checked: '2026-10-29'
  detail: No public OpenAPI, AsyncAPI, GraphQL, gRPC or WSDL contract found on the website.
  evidence:
  - status: 200
    url: https://www.waystationai.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-29'
description: Waystation provides AI‑powered sourcing solutions for consumer packaged goods (CPG) companies. By connecting directly to procurement inboxes, it automatically extracts certificates of analysis, spec sheets, and supplier data from email threads, eliminating manual data entry and reducing coordination tax. The platform streamlines quote capture, RFP creation, and supplier performance tracking, delivering up to ten‑fold ROI and faster sourcing cycles for its customers.
image: https://www.waystationai.com/og-default.png
layout: provider
modified: '2026-10-29'
name: Waystation
nav: Providers
network: true
overview: 'Waystation is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Sourcing, Consumer Packaged Goods, and Procurement.


  Waystation''s developer surface includes engineering blog and 11 more developer resources.'
random_paper: 27
score:
  band: emerging
  composite: 14.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.01
      facet: regulatory
      mean: 15.1
      score: 15.0
      weight: 0.15
    base: 14.09
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.07
  coverage:
    artifact_dirs: 12
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 64.3
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/waystation/waystation-2026-11-03T150011.png
security:
- kind: domain-security
  name: Waystation Domain Security
  slug: waystation-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: trust-center
  name: Waystation Trust Center
  slug: waystation-trust-center
  summary_line: SOC 2
slug: waystation
tags:
- Company
- Artificial Intelligence
- Sourcing
- Consumer Packaged Goods
- Procurement
website: https://waystationai.com/
---
