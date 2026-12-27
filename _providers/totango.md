---
access_model:
  confidence: low
  label: Requires approval
  onboarding: approval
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
  href: https://artifacts.apis.io/totango/hosts/totango-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/totango-hosts.yml
- group: other
  href: https://artifacts.apis.io/totango/vendors/totango-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/totango-vendors.yml
- group: build
  href: https://artifacts.apis.io/totango/packages/totango-packages.yml
  title: ''
  type: SDKs
  url: packages/totango-packages.yml
- group: build
  href: https://artifacts.apis.io/totango/packages/totango-packages.yml
  title: ''
  type: Packages
  url: packages/totango-packages.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.totango.com/legal/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.totango.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.totango.com/press/test
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/totango
- group: auth
  href: https://artifacts.apis.io/totango/security/totango-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/totango-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.totango.com
coverage:
  checked: '2026-12-23'
  detail: OpenAPI spec endpoint requires authentication (401 Unauthorized)
  evidence:
  - status: 401
    url: https://api.totango.com/openapi.json
  reason: auth-required
  state: gated
created: '2026-12-23'
description: Totango, now branded as Odie, offers a Customer Knowledge Engine that leverages AI to deliver smarter, more human‑like insights for post‑sales teams. The platform unifies customer data, automates engagement, and provides token‑efficient, scalable analytics to help businesses improve retention, upsell opportunities, and overall customer success outcomes.
image: https://cdn.prod.website-files.com/674eeb9a1f72bb9513507dfd/677a62cdca2758e3a2efe346_og-tt-revenue-on-repeat.webp
layout: provider
modified: '2026-12-23'
name: Totango
nav: Providers
network: true
overview: Totango is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company.
random_paper: 4
score:
  band: minimal
  composite: 9.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.31
      facet: regulatory
      mean: 15.1
      score: 13.0
      weight: 0.15
    base: 9.53
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.22
  coverage:
    artifact_dirs: 8
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 41.1
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Totango Domain Security
  slug: totango-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: totango
tags:
- Company
website: https://www.totango.com
---
