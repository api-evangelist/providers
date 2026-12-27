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
    agent_skills: verified
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 8.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Ledger provides a developer portal with API reference documentation for Ledger Live integration and wallet API.
  name: Ledger API
  slug: ledger-api
artifact_total: 2
common:
- group: build
  href: https://artifacts.apis.io/ledger2/cli/ledger2-cli.yml
  title: ''
  type: CLI
  url: cli/ledger2-cli.yml
- group: operate
  href: https://artifacts.apis.io/ledger2/changelog/ledger2-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/ledger2-changelog.yml
- group: agent
  href: https://artifacts.apis.io/ledger2/llms/ledger2-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/ledger2-llms.txt
- group: agent
  href: https://artifacts.apis.io/ledger2/well-known/ledger2-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/ledger2-well-known.yml
- group: other
  href: https://artifacts.apis.io/ledger2/hosts/ledger2-hosts.yml
  title: ''
  type: Hosts
  url: hosts/ledger2-hosts.yml
- group: other
  href: https://artifacts.apis.io/ledger2/vendors/ledger2-vendors.yml
  title: ''
  type: Vendors
  url: vendors/ledger2-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://shop.ledger.com/pages/terms-and-conditions
- group: operate
  title: ''
  type: Support
  url: https://support.ledger.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.ledger.com/
- group: auth
  title: ''
  type: Security
  url: https://www.ledger.com/academy/topics/security/what-is-a-cold-wallet
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://dashboard.ledger.com/legal/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://www.ledger.com/press
- group: start
  title: ''
  type: Login
  url: https://dashboard.ledger.com/api/auth/signin/google
- group: operate
  title: ''
  type: ChangeLog
  url: https://developers.ledger.com/changelog
- group: company
  title: ''
  type: Blog
  url: https://www.ledger.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://developers.ledger.com/docs/device-app/getting-started
- group: docs
  title: ''
  type: Documentation
  url: https://developers.ledger.com/
- group: auth
  href: https://artifacts.apis.io/ledger2/security/ledger2-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ledger2-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.ledger.com
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://developers.ledger.com/.well-known/agent-skills/index.json
coverage:
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contract found despite developer portal documentation.
  evidence:
  - status: 200
    url: https://developers.ledger.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-05'
description: Ledger is a leading provider of secure hardware wallets and crypto management solutions, enabling individuals and institutions to safely store, manage, and transact with digital assets. Founded in 2014 and headquartered in Paris with offices worldwide, Ledger offers products such as Ledger Nano, Ledger Stax, and Ledger Live app, alongside enterprise services. The company focuses on security, user-friendly design, and supporting a broad ecosystem of cryptocurrencies and decentralized applications.
image: https://ledger-wp-website-s3-prd.ledger.com/uploads/2026/10/og_home_atom.webp
layout: provider
modified: '2026-12-05'
name: Ledger2
nav: Providers
network: true
overview: 'Ledger2 is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company.


  Ledger2''s developer surface includes CLI, changelog, support, engineering blog, getting-started guide, documentation, and 14 more developer resources.'
random_paper: 37
score:
  band: emerging
  composite: 25.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.02
      facet: regulatory
      mean: 15.1
      score: 21.9
      weight: 0.15
    base: 24.9
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.92
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 43.5
    discoverability: 57.1
    operational_transparency: 38.1
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - france
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - france-iberia
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 25.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/ledger2/ledger2-2026-12-08T224236.png
security:
- kind: domain-security
  name: Ledger2 Domain Security
  slug: ledger2-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: ledger2
tags:
- Company
website: https://www.ledger.com
---
