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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: verified
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.8
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/uctomost-sk/mcp/uctomost-sk-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/uctomost-sk-hosted-mcp.yml
- group: agent
  href: https://artifacts.apis.io/uctomost-sk/llms/uctomost-sk-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/uctomost-sk-llms.txt
- group: other
  href: https://artifacts.apis.io/uctomost-sk/hosts/uctomost-sk-hosts.yml
  title: ''
  type: Hosts
  url: hosts/uctomost-sk-hosts.yml
- group: other
  href: https://artifacts.apis.io/uctomost-sk/vendors/uctomost-sk-vendors.yml
  title: ''
  type: Vendors
  url: vendors/uctomost-sk-vendors.yml
- group: auth
  href: https://artifacts.apis.io/uctomost-sk/security/uctomost-sk-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/uctomost-sk-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://uctomost.sk/
- group: company
  title: ''
  type: Blog
  url: https://uctomost.sk/blog
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://uctomost.sk/privacy
- group: other
  href: https://artifacts.apis.io/uctomost-sk/privacy/uctomost-sk-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/uctomost-sk-privacy-policy.yml
coverage:
  checked: '2026-10-30'
  detail: No public API documentation or machine-readable contract was found on the provider's website or known subdomains.
  evidence:
  - status: 200
    url: https://uctomost.sk/
  reason: no-developer-program
  state: none
created: '2026-10-29'
description: ÚčtoMost is an AI-powered assistant for accounting software, enabling seamless integration with existing accounting systems. It reads financial data and performs write actions with user confirmation, eliminating the need for migration. The platform focuses on secure automation, supporting multiple accounting connectors, and offers a demo request for businesses seeking AI-driven accounting efficiency.
image: https://uctomost.sk/favicon.svg
layout: provider
modified: '2026-10-29'
name: uctomost-sk
nav: Providers
network: true
overview: 'uctomost-sk is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Accounting, Automation, and Fintech.


  uctomost-sk''s developer surface includes engineering blog and 8 more developer resources.'
random_paper: 1
score:
  band: minimal
  composite: 7.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.59
      facet: regulatory
      mean: 15.1
      score: 4.5
      weight: 0.15
    base: 8.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.26
  coverage:
    artifact_dirs: 11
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
    developer_ergonomics: 2.3
    discoverability: 58.3
    operational_transparency: 0.0
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - slovakia
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - cee
    - europe
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 7.3
  provenance:
    mcp: first-party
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
screenshot: https://apis.io/screenshots/uctomost-sk/uctomost-sk-2026-11-03T145341.png
security:
- kind: domain-security
  name: uctomost-sk Domain Security
  slug: uctomost-sk-domain-security
  summary_line: TLSv1.3 · DMARC
slug: uctomost-sk
tags:
- Company
- Artificial Intelligence
- Accounting
- Automation
- Fintech
- Slovakia
website: https://uctomost.sk/
---
