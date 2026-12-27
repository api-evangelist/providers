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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: three_quarters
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
  score: 21.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/hydrant-dev/plans/hydrant-dev-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/hydrant-dev-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/hydrant-dev/cli/hydrant-dev-cli.yml
  title: ''
  type: CLI
  url: cli/hydrant-dev-cli.yml
- group: auth
  href: https://artifacts.apis.io/hydrant-dev/authentication/hydrant-dev-authentication.yml
  title: ''
  type: Authentication
  url: authentication/hydrant-dev-authentication.yml
- group: agent
  href: https://artifacts.apis.io/hydrant-dev/llms/hydrant-dev-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hydrant-dev-llms.txt
- group: auth
  href: https://artifacts.apis.io/hydrant-dev/well-known/hydrant-dev-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/hydrant-dev-security.txt
- group: agent
  href: https://artifacts.apis.io/hydrant-dev/well-known/hydrant-dev-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/hydrant-dev-well-known.yml
- group: other
  href: https://artifacts.apis.io/hydrant-dev/hosts/hydrant-dev-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hydrant-dev-hosts.yml
- group: other
  href: https://artifacts.apis.io/hydrant-dev/vendors/hydrant-dev-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hydrant-dev-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://hydrant.dev/security
- group: company
  title: ''
  type: Newsroom
  url: https://hydrant.dev/media/walkthrough/who-did-it-v2-1080.mp4
- group: start
  title: ''
  type: GettingStarted
  url: https://hydrant.dev/help/using/getting-started
- group: auth
  href: https://artifacts.apis.io/hydrant-dev/security/hydrant-dev-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/hydrant-dev-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/hydrant-dev/security/hydrant-dev-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hydrant-dev-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://hydrant.dev/
- group: docs
  title: ''
  type: Documentation
  url: https://hydrant.dev/help
- group: commercial
  title: ''
  type: Pricing
  url: https://hydrant.dev/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://hydrant.dev/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://hydrant.dev/privacy
coverage:
  checked: '2026-11-12'
  detail: Documentation is provided as HTML pages without any machine‑readable OpenAPI, GraphQL, AsyncAPI, gRPC or WSDL specifications.
  evidence:
  - status: 200
    url: https://hydrant.dev/help
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-11'
description: Hydrant is a web‑based work‑tracking platform that lets teams capture issues, organize projects, and automate workflows with AI‑powered agents. It offers free and paid plans, integrates with GitHub, supports custom agents via scoped MCP access, and provides a CLI for terminal automation. The service focuses on issue boards, sprint planning, and sign‑off workflows, aiming to make work cheap and transparent.
image: https://hydrant.dev/social-card.png
layout: provider
modified: '2026-11-11'
name: Hydrant
nav: Providers
network: true
overview: 'Hydrant is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Collaboration, Project Management, Artificial Intelligence, Issue Tracking, and Software-as-a-Service.


  Hydrant''s developer surface includes CLI, authentication, getting-started guide, documentation, pricing, and 13 more developer resources.'
plans:
- name: Hydrant Plans Pricing
  plan_count: 3
  slug: hydrant-dev-plans-pricing
random_paper: 6
score:
  band: thin
  composite: 28.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.41
      facet: regulatory
      mean: 15.1
      score: 24.5
      weight: 0.15
    base: 26.63
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.04
  coverage:
    artifact_dirs: 11
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 41.9
    discoverability: 67.9
    operational_transparency: 9.5
  previous_composite: 28.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/hydrant-dev/hydrant-dev-2026-12-08T215547.png
security:
- kind: authentication
  name: Hydrant Authentication
  slug: hydrant-dev-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Hydrant Domain Security
  slug: hydrant-dev-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Hydrant Vulnerability Disclosure
  slug: hydrant-dev-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: hydrant-dev
tags:
- Collaboration
- Project Management
- Artificial Intelligence
- Issue Tracking
- Software-as-a-Service
website: https://hydrant.dev/
---
