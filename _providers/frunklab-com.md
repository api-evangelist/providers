---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: FrunkLab provides an AI‑powered wrap design service with an MCP integration. Documentation is available at the Guides page.
  name: FrunkLab API
  slug: frunklab-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/frunklab-com/plans/frunklab-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/frunklab-com-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/frunklab-com/changelog/frunklab-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/frunklab-com-changelog.yml
- group: auth
  href: https://artifacts.apis.io/frunklab-com/security/frunklab-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/frunklab-com-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/frunklab-com/conformance/frunklab-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/frunklab-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/frunklab-com/llms/frunklab-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/frunklab-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/frunklab-com/well-known/frunklab-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/frunklab-com-security.txt
- group: auth
  href: https://artifacts.apis.io/frunklab-com/well-known/frunklab-com-frunklab-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/frunklab-com-frunklab-security.txt
- group: agent
  href: https://artifacts.apis.io/frunklab-com/well-known/frunklab-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/frunklab-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/frunklab-com/hosts/frunklab-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/frunklab-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/frunklab-com/vendors/frunklab-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/frunklab-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.frunklab.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.frunklab.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.frunklab.com/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://www.frunklab.com/news
- group: start
  title: ''
  type: Login
  url: https://www.frunklab.com/login
- group: docs
  title: ''
  type: Documentation
  url: https://www.frunklab.com/guides
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.frunklab.com/changelog
- group: company
  title: ''
  type: Blog
  url: https://www.frunklab.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://www.frunklab.com/guides/new-tesla-owner-paint-shop-setup
- group: auth
  href: https://artifacts.apis.io/frunklab-com/security/frunklab-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/frunklab-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/frunklab-com/security/frunklab-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/frunklab-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://frunklab.com/
coverage:
  checked: '2026-11-09'
  detail: Documentation pages exist but no OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found.
  evidence:
  - status: 200
    url: https://www.frunklab.com/guides
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-08'
description: FrunkLab is an AI‑powered Tesla wrap design studio that lets users create custom Paint Shop wraps for all Tesla models, including Model 3, Model Y, Model S, Model X and Cybertruck. The web‑based tool offers 3D preview, AI‑generated designs, and the ability to upload PNGs from the Tesla app or USB. It also provides an MCP server that integrates with AI assistants such as Claude, ChatGPT, Grok, Cursor and Claude Code, enabling chat‑driven design workflows. Contact is hello@frunklab.com.
image: https://www.frunklab.com/og-default-v6.png
layout: provider
modified: '2026-11-08'
name: FrunkLab
nav: Providers
network: true
overview: 'FrunkLab is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Tesla, Wrap Design, and MCP.


  FrunkLab''s developer surface includes changelog, pricing, documentation, engineering blog, getting-started guide, and 17 more developer resources.'
plans:
- name: FrunkLab Plans Pricing
  plan_count: 4
  slug: frunklab-com-plans-pricing
random_paper: 17
score:
  band: thin
  composite: 32.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.13
      facet: regulatory
      mean: 15.1
      score: 29.3
      weight: 0.15
    base: 29.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.09
  coverage:
    artifact_dirs: 15
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 76.8
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 32.1
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/frunklab-com/frunklab-com-2026-12-08T211130.png
security:
- kind: domain-security
  name: FrunkLab Domain Security
  slug: frunklab-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: FrunkLab Vulnerability Disclosure
  slug: frunklab-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: frunklab-com
tags:
- Company
- Artificial Intelligence
- Tesla
- Wrap Design
- MCP
website: https://frunklab.com/
---
