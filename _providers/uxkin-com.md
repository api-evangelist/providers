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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 21.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Connect your coding agent to UXKIN via MCP as described in the documentation.
  name: UXKIN API
  slug: uxkin-api
artifact_total: 3
common:
- group: auth
  title: ''
  type: Security
  url: https://github.com/uxkin/agent/blob/main/SECURITY.md
- group: auth
  href: https://artifacts.apis.io/uxkin-com/well-known/uxkin-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/uxkin-com-security.txt
- group: agent
  href: https://artifacts.apis.io/uxkin-com/well-known/uxkin-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/uxkin-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/uxkin-com/hosts/uxkin-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/uxkin-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/uxkin-com/vendors/uxkin-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/uxkin-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://uxkin.com/terms
- group: operate
  title: ''
  type: StatusPage
  url: https://uxkin.com/status
- group: start
  title: ''
  type: SignUp
  url: https://uxkin.com/signup?next=%2F
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://uxkin.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://uxkin.com/pricing
- group: docs
  title: ''
  type: Documentation
  url: https://uxkin.com/docs
- group: auth
  href: https://artifacts.apis.io/uxkin-com/security/uxkin-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/uxkin-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/uxkin-com/security/uxkin-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/uxkin-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://uxkin.com/
created: '2026-11-27'
description: UXKIN provides a curated collection of real UI design references for coding agents, offering over 500,000 real screens and 15,000+ website design systems. It includes a DESIGN.md and more than 30,000 UI elements, enabling agents like Claude, Cursor, and Codex to access high-quality design assets. The platform also offers monthly and lifetime subscription plans for full access.
image: https://uxkin.com/opengraph-image?6d9da35b8d2e249f
layout: provider
modified: '2026-11-27'
name: UXKIN
nav: Providers
network: true
overview: 'UXKIN is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include UI, Design, References, Coding Agents, and Subscription.


  UXKIN''s developer surface includes signup flow, pricing, documentation, and 11 more developer resources.'
random_paper: 3
score:
  band: emerging
  composite: 20.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.68
      facet: regulatory
      mean: 15.1
      score: 26.3
      weight: 0.15
    base: 18.98
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.66
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 67.9
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 20.7
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 26.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: UXKIN Domain Security
  slug: uxkin-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: UXKIN Vulnerability Disclosure
  slug: uxkin-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: uxkin-com
tags:
- UI
- Design
- References
- Coding Agents
- Subscription
website: https://uxkin.com/
---
