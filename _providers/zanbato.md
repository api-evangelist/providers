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
  href: https://artifacts.apis.io/zanbato/hosts/zanbato-hosts.yml
  title: ''
  type: Hosts
  url: hosts/zanbato-hosts.yml
- group: other
  href: https://artifacts.apis.io/zanbato/vendors/zanbato-vendors.yml
  title: ''
  type: Vendors
  url: vendors/zanbato-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Zanbato
- group: auth
  href: https://artifacts.apis.io/zanbato/security/zanbato-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zanbato-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.zanbato.com
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.zanbato.com/privacy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.zanbato.com/tos/
coverage:
  checked: '2026-12-18'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other contract found at https://api.zanbato.com/openapi.json (DNS resolution failed)
  evidence:
  - status: error
    url: https://api.zanbato.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-18'
description: Zanbato is a multi‑billion‑dollar private investment firm that partners with founders building foundational technologies across AI, aerospace, defense, energy, fintech, crypto, data & analytics, and infrastructure. It manages long‑term capital to support consequential technology companies, offering strategic partnership, global networks, founder‑aligned governance, and structured capital solutions. The firm’s portfolio focuses on companies developing the infrastructure of the future, providing both financial resources and operational support to accelerate growth and international expansion.
image: https://www.zanbato.com/static/images/zanbato_logos/og_logo.png
layout: provider
modified: '2026-12-18'
name: Zanbato
nav: Providers
network: true
overview: Zanbato is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Investment, Private Equity, Technology, Venture Capital, and Founder Support.
random_paper: 31
score:
  band: minimal
  composite: 7.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 8.84
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.85
  coverage:
    artifact_dirs: 7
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
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 7.9
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Zanbato Domain Security
  slug: zanbato-domain-security
  summary_line: TLSv1.3 · DMARC
slug: zanbato
tags:
- Investment
- Private Equity
- Technology
- Venture Capital
- Founder Support
website: https://www.zanbato.com
---
