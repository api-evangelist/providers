---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - authentication
  - security
  trial: false
  try_now: false
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: platform
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
  score: 15.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Kasada API protection platform
  name: Kasada API
  slug: kasada-api
artifact_total: 4
common:
- group: auth
  title: ''
  type: Compliance
  url: https://www.kasada.io/compliance
- group: auth
  href: https://artifacts.apis.io/kasada/authentication/kasada-authentication.yml
  title: ''
  type: Authentication
  url: authentication/kasada-authentication.yml
- group: agent
  href: https://artifacts.apis.io/kasada/llms/kasada-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kasada-llms.txt
- group: agent
  href: https://artifacts.apis.io/kasada/well-known/kasada-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/kasada-well-known.yml
- group: other
  href: https://artifacts.apis.io/kasada/hosts/kasada-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kasada-hosts.yml
- group: other
  href: https://artifacts.apis.io/kasada/vendors/kasada-vendors.yml
  title: ''
  type: Vendors
  url: vendors/kasada-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.kasada.io/privacy-policy
- group: start
  title: ''
  type: GettingStarted
  url: https://www.kasada.io/get-started
- group: start
  title: ''
  type: DeveloperPortal
  url: https://portal.kasada.io/
- group: company
  title: ''
  type: Blog
  url: https://www.kasada.io/blog
- group: docs
  title: ''
  type: APIReference
  url: https://www.kasada.io/.well-known/api-catalog
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/kasada
- group: auth
  href: https://artifacts.apis.io/kasada/security/kasada-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/kasada-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/kasada/security/kasada-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kasada-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.kasada.io/
coverage:
  checked: '2026-12-05'
  detail: Developer portal https://portal.kasada.io/ returns rendered HTML with no machine‑readable OpenAPI spec
  evidence:
  - status: 200
    url: https://portal.kasada.io/
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-04'
description: Kasada provides advanced bot mitigation and API protection solutions, safeguarding enterprises from automated threats, credential stuffing, and fraudulent activity. Their platform leverages AI-driven detection to identify and block malicious bots, scrapers, and abusive agents across web and API surfaces. Kasada serves a wide range of industries including finance, retail, travel, and energy, offering tools such as Bot Defense, Account Intelligence, and AI Agent Trust Management to protect customer data and business logic.
image: https://cdn.sanity.io/images/dz82zqzq/production/2ff2fb85773928d23af4b0f1990b87bf4e8c0867-1200x630.png?w=1200&h=630&fit=crop&auto=format
layout: provider
modified: '2026-12-04'
name: Kasada
nav: Providers
network: true
overview: 'Kasada is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Security, Bot Protection, API Protection, and Fraud Prevention.


  Kasada''s developer surface includes authentication, getting-started guide, engineering blog, API reference, and 11 more developer resources.'
random_paper: 13
score:
  band: emerging
  composite: 21.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.48
      facet: regulatory
      mean: 15.1
      score: 18.3
      weight: 0.15
    base: 20.76
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.24
  coverage:
    artifact_dirs: 12
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 41.9
    discoverability: 75.0
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 21.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kasada/kasada-2026-12-08T222457.png
security:
- kind: authentication
  name: Kasada Authentication
  slug: kasada-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Kasada Domain Security
  slug: kasada-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Kasada Trust Center
  slug: kasada-trust-center
  summary_line: SOC 2, PCI DSS
slug: kasada
tags:
- Company
- Security
- Bot Protection
- API Protection
- Fraud Prevention
website: https://www.kasada.io/
---
