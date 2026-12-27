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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Veson Nautical provides a commercial maritime freight management platform with AI-driven modules for maritime traders and operators.
  name: Veson Nautical API
  slug: veson-nautical-api
artifact_total: 2
common:
- group: operate
  href: https://artifacts.apis.io/veson/changelog/veson-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/veson-changelog.yml
- group: design
  href: https://artifacts.apis.io/veson/conformance/veson-conformance.yml
  title: ''
  type: Conformance
  url: conformance/veson-conformance.yml
- group: agent
  href: https://artifacts.apis.io/veson/llms/veson-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/veson-llms.txt
- group: agent
  href: https://artifacts.apis.io/veson/well-known/veson-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/veson-well-known.yml
- group: other
  href: https://artifacts.apis.io/veson/hosts/veson-hosts.yml
  title: ''
  type: Hosts
  url: hosts/veson-hosts.yml
- group: other
  href: https://artifacts.apis.io/veson/vendors/veson-vendors.yml
  title: ''
  type: Vendors
  url: vendors/veson-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://veson.com/terms/
- group: operate
  title: ''
  type: Support
  url: http://help.veson.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.veson.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://veson.com/privacy/
- group: company
  title: ''
  type: Newsroom
  url: https://veson.com/news/
- group: company
  title: ''
  type: Blog
  url: https://veson.com/blog/
- group: start
  title: ''
  type: GettingStarted
  url: https://help.veson.com/shipfix/can-shipfix-work-with-any-email-setup
- group: docs
  title: ''
  type: Documentation
  url: https://help.veson.com/
- group: auth
  href: https://artifacts.apis.io/veson/security/veson-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/veson-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://veson.com
coverage:
  checked: '2026-11-28'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found on Veson's documented sites.
  evidence:
  - status: 200
    url: https://veson.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-27'
description: Veson Nautical provides a commercial maritime freight management platform that leverages AI and a comprehensive data foundation to help maritime traders and operators make informed decisions. The Veson Platform offers modules such as IMIM contract management, Shipfix AI‑driven fixture clarity, VesselsValue vessel valuations, and Q88 tanker information management. Over 20 years of experience serve 38K users across 100+ countries, handling billions in freight value. The company emphasizes client success, innovation, and decarbonization, delivering integrated workflows, analytics, and collaboration tools for chartering, trading, operations, and supply‑chain management.
image: https://veson.com/wp-content/uploads/2024/01/Veson-Web-Preview-Image.jpg
layout: provider
modified: '2026-11-27'
name: Veson Nautical
nav: Providers
network: true
overview: 'Veson Nautical is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Maritime, Freight, Artificial Intelligence, and Platform.


  Veson Nautical''s developer surface includes changelog, support, engineering blog, getting-started guide, documentation, and 11 more developer resources.'
random_paper: 35
score:
  band: emerging
  composite: 22.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    base: 21.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.99
  coverage:
    artifact_dirs: 11
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 66.1
    operational_transparency: 28.6
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 22.0
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Veson Nautical Domain Security
  slug: veson-domain-security
  summary_line: TLSv1.3 · DMARC
slug: veson
tags:
- Company
- Maritime
- Freight
- Artificial Intelligence
- Platform
website: https://veson.com
---
