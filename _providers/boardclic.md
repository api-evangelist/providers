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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: BoardClic provides a SaaS platform for board management and governance. Documentation is hosted at the Help Center but no machine‑readable contract was found.
  name: BoardClic API
  slug: boardclic-api
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/boardclic/well-known/boardclic-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/boardclic-help-security.txt
- group: agent
  href: https://artifacts.apis.io/boardclic/well-known/boardclic-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/boardclic-well-known.yml
- group: other
  href: https://artifacts.apis.io/boardclic/hosts/boardclic-hosts.yml
  title: ''
  type: Hosts
  url: hosts/boardclic-hosts.yml
- group: auth
  title: ''
  type: Security
  url: https://boardclic.com/security
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/BoardClic
- group: auth
  href: https://artifacts.apis.io/boardclic/security/boardclic-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/boardclic-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://boardclic.com/
- group: docs
  title: ''
  type: Documentation
  url: https://boardclic.com/about
- group: docs
  title: ''
  type: APIReference
  url: https://boardclic.com/platform
- group: start
  title: ''
  type: GettingStarted
  url: https://boardclic.com/demo-request
- group: operate
  title: ''
  type: Support
  url: https://boardclic.com/contact
- group: company
  title: ''
  type: Blog
  url: https://boardclic.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://boardclic.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://boardclic.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://boardclic.com/privacy
- group: start
  title: ''
  type: SignUp
  url: https://boardclic.com/demo-request
- group: commercial
  href: https://artifacts.apis.io/boardclic/terms/boardclic-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/boardclic-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/boardclic/privacy/boardclic-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/boardclic-privacy-policy.yml
- group: commercial
  href: https://artifacts.apis.io/boardclic/data-license/boardclic-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/boardclic-data-license.yml
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://boardclic.com/
  reason: no-developer-program
  state: none
created: '2026-10-15'
description: BoardClic provides a digital platform that enables boards and private equity firms to conduct board, CEO, management and committee reviews, generate governance scores, and receive data‑driven insights. The service includes advisory modules, document analysis with secure digital signing, and AI‑enhanced assessments such as ESG maturity. It is used by over 600 boards worldwide to improve board performance and alignment.
image: https://framerusercontent.com/assets/tMFSHAvDh7sRL98KRr0wNQbG46c.png
layout: provider
modified: '2026-10-15'
name: BoardClic
nav: Providers
network: true
overview: 'BoardClic is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Boards, Governance, Artificial Intelligence, Analytics, and Software-as-a-Service.


  BoardClic''s developer surface includes documentation, API reference, getting-started guide, support, engineering blog, pricing, signup flow, and 12 more developer resources.'
random_paper: 11
score:
  band: emerging
  composite: 25.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.01
      facet: regulatory
      mean: 15.1
      score: 15.2
      weight: 0.15
    base: 24.99
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.0
  coverage:
    artifact_dirs: 12
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 46.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 67.9
    operational_transparency: 14.3
  previous_composite: 25.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/boardclic/boardclic-2026-11-03T122107.png
security:
- kind: domain-security
  name: BoardClic Domain Security
  slug: boardclic-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: boardclic
tags:
- Boards
- Governance
- Artificial Intelligence
- Analytics
- Software-as-a-Service
website: https://boardclic.com/
---
