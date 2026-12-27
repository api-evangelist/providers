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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- baseURL: https://entidex.com/api/v1
  baseurl_source: declared
  description: Entidex public API providing organisation intelligence services.
  name: Entidex API
  slug: entidex-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/entidex-com/plans/entidex-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/entidex-com-plans-pricing.yml
- group: build
  href: https://artifacts.apis.io/entidex-com/cli/entidex-com-cli.yml
  title: ''
  type: CLI
  url: cli/entidex-com-cli.yml
- group: auth
  href: https://artifacts.apis.io/entidex-com/security/entidex-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/entidex-com-vulnerability-disclosure.yml
- group: design
  href: https://artifacts.apis.io/entidex-com/conformance/entidex-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/entidex-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/entidex-com/llms/entidex-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/entidex-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/entidex-com/well-known/entidex-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/entidex-com-security.txt
- group: auth
  href: https://artifacts.apis.io/entidex-com/well-known/entidex-com-dev-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/entidex-com-dev-security.txt
- group: agent
  href: https://artifacts.apis.io/entidex-com/well-known/entidex-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/entidex-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/entidex-com/hosts/entidex-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/entidex-com-hosts.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://entidex.com/status
- group: start
  title: ''
  type: Login
  url: https://entidex.com/login
- group: auth
  href: https://artifacts.apis.io/entidex-com/security/entidex-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/entidex-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/entidex-com/security/entidex-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/entidex-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://entidex.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://entidex.com/developers
- group: docs
  title: ''
  type: Documentation
  url: https://entidex.com/api
- group: docs
  title: ''
  type: APIReference
  url: https://entidex.com/api
- group: start
  title: ''
  type: GettingStarted
  url: https://entidex.com/developers
- group: operate
  title: ''
  type: Support
  url: https://entidex.com/support
- group: commercial
  title: ''
  type: Pricing
  url: https://entidex.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://entidex.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://entidex.com/privacy
created: '2026-11-06'
description: Entidex Ltd provides organisation intelligence for the UK, offering tools to resolve companies, charities and public bodies to official records, monitor changes across registers, the web and AI engines, and integrate insights via its Bridge platform. Products include Radar ID checks, research reports, and AI‑driven visibility services, helping users know, see, watch and act on organisational data.
image: https://entidex.com/opengraph-image
layout: provider
modified: '2026-11-06'
name: Entidex
nav: Providers
network: true
overview: 'Entidex is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Organisation Intelligence, United Kingdom, and Data Integration.


  Entidex''s developer surface includes CLI, documentation, API reference, getting-started guide, support, pricing, and 16 more developer resources.'
plans:
- name: Entidex Plans Pricing
  plan_count: 6
  slug: entidex-com-plans-pricing
random_paper: 37
score:
  band: developing
  composite: 48.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.71
      facet: regulatory
      mean: 15.1
      score: 26.5
      weight: 0.15
    base: 46.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 48.22
  coverage:
    artifact_dirs: 13
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 44.6
    developer_ergonomics: 51.2
    discoverability: 75.0
    operational_transparency: 23.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    countries:
    - united-kingdom
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
    - united-kingdom-ireland
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 48.2
  provenance:
    conformance: first-party
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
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
    score: 26.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: domain-security
  name: Entidex Domain Security
  slug: entidex-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Entidex Vulnerability Disclosure
  slug: entidex-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: entidex-com
tags:
- Company
- Organisation Intelligence
- United Kingdom
- Data Integration
website: https://entidex.com/
---
