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
    markdown_negotiation: true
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
  score: 1.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: NYDIG provides a digital investment platform API (details not publicly documented).
  name: NYDIG API
  slug: nydig-api
artifact_total: 3
common:
- group: auth
  title: ''
  type: Security
  url: https://clarity.com/vdp
- group: other
  href: https://artifacts.apis.io/new-york-digital-investment-group/hosts/new-york-digital-investment-group-hosts.yml
  title: ''
  type: Hosts
  url: hosts/new-york-digital-investment-group-hosts.yml
- group: other
  href: https://artifacts.apis.io/new-york-digital-investment-group/vendors/new-york-digital-investment-group-vendors.yml
  title: ''
  type: Vendors
  url: vendors/new-york-digital-investment-group-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.nydig.com/legal/privacy-policy
- group: auth
  href: https://artifacts.apis.io/new-york-digital-investment-group/security/new-york-digital-investment-group-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/new-york-digital-investment-group-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/new-york-digital-investment-group/security/new-york-digital-investment-group-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/new-york-digital-investment-group-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.nydig.com/
coverage:
  checked: '2026-12-16'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other contract files were found on the provider's hosts.
  evidence:
  - status: 0
    url: https://api.nydig.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-16'
description: New York Digital Investment Group is an investment firm focused on digital assets and technology-driven companies. The organization seeks to provide capital and strategic support to emerging businesses in the fintech, blockchain, and digital services sectors, leveraging deep industry expertise and a network of partners to accelerate growth and innovation across its portfolio.
image: https://cdn.prod.website-files.com/614e11526f6630959fc98679/651b529d8457c1a7bf246282_NYDIG-Meta-IMG.webp
layout: provider
modified: '2026-12-16'
name: New York Digital Investment Group
nav: Providers
network: true
overview: New York Digital Investment Group is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Investment, Digital Assets, Fintech, and Blockchain.
random_paper: 35
score:
  band: minimal
  composite: 9.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.59
      facet: regulatory
      mean: 15.1
      score: 19.0
      weight: 0.15
    base: 8.65
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.23
  coverage:
    artifact_dirs: 7
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 57.1
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: New York Digital Investment Group Domain Security
  slug: new-york-digital-investment-group-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: New York Digital Investment Group Vulnerability Disclosure
  slug: new-york-digital-investment-group-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: new-york-digital-investment-group
tags:
- Company
- Investment
- Digital Assets
- Fintech
- Blockchain
website: https://www.nydig.com/
---
