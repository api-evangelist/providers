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
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 1.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/maze-businessproductivity-software/well-known/maze-businessproductivity-software-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/maze-businessproductivity-software-security.txt
- group: auth
  href: https://artifacts.apis.io/maze-businessproductivity-software/well-known/maze-businessproductivity-software-auth-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/maze-businessproductivity-software-auth-security.txt
- group: agent
  href: https://artifacts.apis.io/maze-businessproductivity-software/well-known/maze-businessproductivity-software-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/maze-businessproductivity-software-well-known.yml
- group: commercial
  href: https://artifacts.apis.io/maze-businessproductivity-software/plans/maze-businessproductivity-software-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/maze-businessproductivity-software-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/maze-businessproductivity-software/conformance/maze-businessproductivity-software-conformance.yml
  title: ''
  type: Conformance
  url: conformance/maze-businessproductivity-software-conformance.yml
- group: agent
  href: https://artifacts.apis.io/maze-businessproductivity-software/llms/maze-businessproductivity-software-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/maze-businessproductivity-software-llms.txt
- group: other
  href: https://artifacts.apis.io/maze-businessproductivity-software/hosts/maze-businessproductivity-software-hosts.yml
  title: ''
  type: Hosts
  url: hosts/maze-businessproductivity-software-hosts.yml
- group: other
  href: https://artifacts.apis.io/maze-businessproductivity-software/vendors/maze-businessproductivity-software-vendors.yml
  title: ''
  type: Vendors
  url: vendors/maze-businessproductivity-software-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://maze.co/tos/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.maze.co/
- group: auth
  title: ''
  type: Security
  url: https://maze.co/security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://maze.co/privacy-policy/
- group: commercial
  title: ''
  type: Pricing
  url: https://maze.co/pricing/
- group: company
  title: ''
  type: Newsroom
  url: https://maze.co/newsroom/
- group: start
  title: ''
  type: Login
  url: https://auth.maze.co/login
- group: company
  title: ''
  type: Blog
  url: https://maze.co/blog/
- group: start
  title: ''
  type: GettingStarted
  url: https://help.maze.co/articles/4777475916-maze-quick-start
- group: docs
  title: ''
  type: Documentation
  url: https://help.maze.co/
- group: auth
  href: https://artifacts.apis.io/maze-businessproductivity-software/security/maze-businessproductivity-software-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/maze-businessproductivity-software-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/maze-businessproductivity-software/security/maze-businessproductivity-software-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/maze-businessproductivity-software-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://maze.co
coverage:
  checked: '2026-12-15'
  detail: The company provides private market investing services and does not expose a software API.
  evidence:
  - status: 200
    url: https://www.clarity.com
  reason: not-a-software-company
  state: none
created: '2026-12-15'
description: Maze provides a market and user research platform that enables user researchers, designers, product managers and other teams to run qualitative and quantitative studies such as usability testing, concept testing, surveys, and moderated interviews. The service includes a participant panel of over 6 million users, AI‑assisted study building and automated reporting, and integrations that embed results into everyday workflows. It is offered as a SaaS solution for both B2B and B2C research needs.
image: https://www.datocms-assets.com/38511/1762727117-og-image-default.jpg?auto=format
layout: provider
modified: '2026-12-15'
name: Maze Businessproductivity Software
nav: Providers
network: true
overview: 'Maze Businessproductivity Software is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Market Research, User Testing, Software-as-a-Service, Artificial Intelligence, and Research Platform.


  Maze Businessproductivity Software''s developer surface includes pricing, engineering blog, getting-started guide, documentation, and 17 more developer resources.'
plans:
- name: Maze Businessproductivity Software Plans Pricing
  plan_count: 2
  slug: maze-businessproductivity-software-plans-pricing
random_paper: 4
score:
  band: thin
  composite: 28.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.54
      facet: regulatory
      mean: 15.1
      score: 25.4
      weight: 0.15
    base: 27.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.91
  coverage:
    artifact_dirs: 8
    catalog_earned: 35.0
    catalog_earned_first_party: 8.0
    catalog_gap: 80.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 67.9
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 28.9
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 25.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Maze Businessproductivity Software Domain Security
  slug: maze-businessproductivity-software-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Maze Businessproductivity Software Vulnerability Disclosure
  slug: maze-businessproductivity-software-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: maze-businessproductivity-software
tags:
- Market Research
- User Testing
- Software-as-a-Service
- Artificial Intelligence
- Research Platform
- Participant Panel
website: https://maze.co
---
