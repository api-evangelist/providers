---
access_model:
  confidence: medium
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
    cli: half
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
  score: 5.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/noxgild-com/plans/noxgild-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/noxgild-com-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/noxgild-com/cli/noxgild-com-cli.yml
  title: ''
  type: CLI
  url: cli/noxgild-com-cli.yml
- group: auth
  href: https://artifacts.apis.io/noxgild-com/authentication/noxgild-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/noxgild-com-authentication.yml
- group: auth
  href: https://artifacts.apis.io/noxgild-com/well-known/noxgild-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/noxgild-com-security.txt
- group: agent
  href: https://artifacts.apis.io/noxgild-com/well-known/noxgild-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/noxgild-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/noxgild-com/hosts/noxgild-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/noxgild-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/noxgild-com/vendors/noxgild-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/noxgild-com-vendors.yml
- group: start
  title: ''
  type: DeveloperPortal
  url: https://noxgild.com/solutions/developers
- group: docs
  title: ''
  type: APIReference
  url: https://noxgild.com/docs/reference/cli
- group: auth
  href: https://artifacts.apis.io/noxgild-com/security/noxgild-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/noxgild-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/noxgild-com/security/noxgild-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/noxgild-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://noxgild.com/
- group: docs
  title: ''
  type: Documentation
  url: https://noxgild.com/docs
- group: start
  title: ''
  type: GettingStarted
  url: https://noxgild.com/docs/getting-started/overview
- group: commercial
  title: ''
  type: Pricing
  url: https://noxgild.com/pricing
- group: auth
  title: ''
  type: Security
  url: https://noxgild.com/security
- group: operate
  title: ''
  type: Support
  url: https://noxgild.com/support
- group: company
  title: ''
  type: Blog
  url: https://noxgild.com/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://noxgild.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://noxgild.com/privacy
coverage:
  checked: '2026-11-19'
  detail: Documentation is public HTML but provides no machine‑readable OpenAPI, AsyncAPI, GraphQL, gRPC or WSDL specifications.
  evidence:
  - status: 200
    url: https://noxgild.com/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-19'
description: Noxgild provides a platform that lets AI agents work on your computer across Windows, macOS, Linux, and cloud browsers. It integrates with tools like ChatGPT, Claude, Cursor, and Codex, offering persistent processes, signed‑in sessions, and native desktop apps. The service includes human approval gates, security controls, and a range of capabilities for browsing, file management, and application automation, targeting developers and enterprises seeking AI‑enhanced workflows.
image: https://noxgild.com/og-image.jpg
layout: provider
modified: '2026-11-19'
name: Noxgild
nav: Providers
network: true
overview: 'Noxgild is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Automation, Productivity, Integration, and Platform.


  Noxgild''s developer surface includes CLI, authentication, API reference, documentation, getting-started guide, pricing, support, and 13 more developer resources.'
plans:
- name: Noxgild Plans Pricing
  plan_count: 2
  slug: noxgild-com-plans-pricing
random_paper: 1
score:
  band: thin
  composite: 29.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.24
      facet: regulatory
      mean: 15.1
      score: 23.4
      weight: 0.15
    base: 28.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.91
  coverage:
    artifact_dirs: 11
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 65.1
    discoverability: 58.9
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 29.9
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Noxgild Authentication
  slug: noxgild-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Noxgild Domain Security
  slug: noxgild-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Noxgild Vulnerability Disclosure
  slug: noxgild-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: noxgild-com
tags:
- Artificial Intelligence
- Automation
- Productivity
- Integration
- Platform
website: https://noxgild.com/
---
