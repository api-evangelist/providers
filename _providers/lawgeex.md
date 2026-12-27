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
  href: https://artifacts.apis.io/lawgeex/hosts/lawgeex-hosts.yml
  title: ''
  type: Hosts
  url: hosts/lawgeex-hosts.yml
- group: other
  href: https://artifacts.apis.io/lawgeex/vendors/lawgeex-vendors.yml
  title: ''
  type: Vendors
  url: vendors/lawgeex-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.lawgeex.com/terms-of-use/
- group: auth
  title: ''
  type: Security
  url: https://www.lawgeex.com/platform/security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.lawgeex.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://www.lawgeex.com/media
- group: company
  title: ''
  type: Blog
  url: https://blog.lawgeex.com/
- group: auth
  href: https://artifacts.apis.io/lawgeex/security/lawgeex-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lawgeex-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.lawgeex.com
coverage:
  checked: '2026-12-05'
  detail: No public API documentation or machine‑readable specification was found on Lawgeex's website.
  evidence:
  - status: 200
    url: https://www.lawgeex.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-05'
description: Lawgeex offers an AI‑powered contract review automation platform designed to help enterprises streamline contract approval, enforce policy compliance, and mitigate legal risk. The patented technology automatically redlines contracts, provides detailed analytics, and integrates with leading SaaS tools such as Salesforce, Microsoft Teams, and DocuSign. By accelerating review cycles, Lawgeex enables faster deal closures, reduces operational costs, and improves governance for legal teams across industries.
layout: provider
modified: '2026-12-05'
name: Lawgeex
nav: Providers
network: true
overview: 'Lawgeex is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Contract Automation, Legal Tech, and Software-as-a-Service.


  Lawgeex''s developer surface includes engineering blog and 8 more developer resources.'
random_paper: 29
score:
  band: minimal
  composite: 9.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 9.74
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.58
  coverage:
    artifact_dirs: 10
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 46.4
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.6
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lawgeex/lawgeex-2026-12-08T224032.png
security:
- kind: domain-security
  name: Lawgeex Domain Security
  slug: lawgeex-domain-security
  summary_line: TLSv1.3 · DMARC
slug: lawgeex
tags:
- Company
- Artificial Intelligence
- Contract Automation
- Legal Tech
- Software-as-a-Service
website: https://www.lawgeex.com
---
