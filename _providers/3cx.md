---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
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
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/3cx/plans/3cx-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/3cx-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/3cx/conformance/3cx-conformance.yml
  title: ''
  type: Conformance
  url: conformance/3cx-conformance.yml
- group: auth
  href: https://artifacts.apis.io/3cx/well-known/3cx-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/3cx-security.txt
- group: agent
  href: https://artifacts.apis.io/3cx/well-known/3cx-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/3cx-well-known.yml
- group: other
  href: https://artifacts.apis.io/3cx/hosts/3cx-hosts.yml
  title: ''
  type: Hosts
  url: hosts/3cx-hosts.yml
- group: other
  href: https://artifacts.apis.io/3cx/vendors/3cx-vendors.yml
  title: ''
  type: Vendors
  url: vendors/3cx-vendors.yml
- group: build
  href: https://artifacts.apis.io/3cx/packages/3cx-packages.yml
  title: ''
  type: SDKs
  url: packages/3cx-packages.yml
- group: build
  href: https://artifacts.apis.io/3cx/packages/3cx-packages.yml
  title: ''
  type: Packages
  url: packages/3cx-packages.yml
- group: start
  title: ''
  type: SignUp
  url: https://www.3cx.com/blog/news/register-on-forum/
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.3cx.com/blog/releases/v18-u8/
- group: company
  title: ''
  type: Blog
  url: https://www.3cx.com/blog/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.3cx.com/docs/manual/create-extensions/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/3cx
- group: auth
  href: https://artifacts.apis.io/3cx/security/3cx-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/3cx-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.3cx.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.3cx.com/docs/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.3cx.com/pricing/
- group: operate
  title: ''
  type: Support
  url: https://www.3cx.com/contact/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.3cx.com/developer/
coverage:
  checked: '2026-10-26'
  detail: The developer portal URL https://www.3cx.com/developer/ returns 404, indicating no public API program.
  evidence:
  - status: 404
    url: https://www.3cx.com/developer/
  reason: no-developer-program
  state: none
created: '2026-10-26'
description: 3CX provides a unified communications solution offering a software‑based IP PBX, video conferencing, live chat, and AI‑enhanced features such as an AI Receptionist and call transcription. The platform serves businesses of all sizes, enabling on‑premises, cloud, or hybrid deployments with robust call‑center reporting and integration capabilities.
image: https://www.3cx.com/wp-content/uploads/2026/05/OG-Home-Page-X-1200x675-v1.png
layout: provider
modified: '2026-10-26'
name: 3CX
nav: Providers
network: true
overview: '3CX is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Communications, VoIP, Artificial Intelligence, and Unified Communications.


  3CX''s developer surface includes signup flow, changelog, engineering blog, getting-started guide, documentation, pricing, support, and 12 more developer resources.'
plans:
- name: 3CX Plans Pricing
  plan_count: 42
  slug: 3cx-plans-pricing
random_paper: 30
score:
  band: thin
  composite: 27.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.22
      facet: regulatory
      mean: 15.1
      score: 13.6
      weight: 0.15
    base: 27.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.49
  coverage:
    artifact_dirs: 11
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 58.9
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 27.5
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: 3CX Domain Security
  slug: 3cx-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: 3cx
tags:
- Company
- Communications
- VoIP
- Artificial Intelligence
- Unified Communications
website: https://www.3cx.com/
---
