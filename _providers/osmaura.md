---
access_model:
  confidence: high
  label: Paid ($1,000/month) · Invitation and approval onboarding
  onboarding: approval
  pricing: paid
  public: false
  source:
  - plans
  - authentication
  - https://dashboard.osmaura.com/signals/docs
  trial: false
  try_now: false
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: na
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 29.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Osmaura Agentic Access
  operation_count: 4
  slug: osmaura-agentic-access
  summary_line: 4 operations
api_count: 1
apis:
- baseURL: https://dashboard.osmaura.com
  baseurl_source: declared
  description: The Prospect Editions API from Osmaura — 1 operation(s) for prospect editions.
  name: Osmaura Prospect Editions API
  slug: osmaura-prospect-editions-api
- baseURL: https://dashboard.osmaura.com
  baseurl_source: declared
  description: The Prospects API from Osmaura — 1 operation(s) for prospects.
  name: Osmaura Prospects API
  slug: osmaura-prospects-api
- baseURL: https://dashboard.osmaura.com
  baseurl_source: declared
  description: The Signal Editions API from Osmaura — 1 operation(s) for signal editions.
  name: Osmaura Signal Editions API
  slug: osmaura-signal-editions-api
- baseURL: https://dashboard.osmaura.com
  baseurl_source: declared
  description: The Signals API from Osmaura — 1 operation(s) for signals.
  name: Osmaura Signals API
  slug: osmaura-signals-api
artifact_total: 14
common:
- group: other
  href: https://artifacts.apis.io/osmaura/capabilities/osmaura-capability-edges.yml
  title: Osmaura Business Capability Map
  type: CapabilityMap
  url: capabilities/osmaura-capability-edges.yml
- group: other
  href: https://artifacts.apis.io/osmaura/overlays/osmaura-prospect-overlay.yaml
  title: ''
  type: Overlay
  url: overlays/osmaura-prospect-overlay.yaml
- group: agent
  href: https://artifacts.apis.io/osmaura/agentic-access/osmaura-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/osmaura-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/osmaura/authentication/osmaura-authentication.yml
  title: ''
  type: Authentication
  url: authentication/osmaura-authentication.yml
- group: auth
  href: https://artifacts.apis.io/osmaura/security/osmaura-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/osmaura-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://osmaura.com
- group: start
  title: Book an intro meeting
  type: SignUp
  url: https://cal.com/osmaura-ycs26/intro-meeting
- group: operate
  title: Contact founders
  type: Support
  url: mailto:founders@osmaura.com
- group: start
  title: Signals dashboard
  type: DeveloperPortal
  url: https://dashboard.osmaura.com/signals
- group: docs
  title: Osmaura API documentation
  type: Documentation
  url: https://dashboard.osmaura.com/signals/docs
- group: docs
  title: Prospect API reference
  type: APIReference
  url: https://dashboard.osmaura.com/signals/docs#prospects
- group: start
  title: Quickstart
  type: GettingStarted
  url: https://dashboard.osmaura.com/signals/docs#quickstart
- group: commercial
  title: Organization access — $1,000/month
  type: Pricing
  url: https://dashboard.osmaura.com/
- group: commercial
  href: https://artifacts.apis.io/osmaura/plans/osmaura-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/osmaura-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/osmaura/rate-limits/osmaura-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/osmaura-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/osmaura/conventions/osmaura-conventions.yml
  title: ''
  type: Conventions
  url: conventions/osmaura-conventions.yml
- group: design
  href: https://artifacts.apis.io/osmaura/errors/osmaura-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/osmaura-problem-types.yml
- group: design
  href: https://artifacts.apis.io/osmaura/lifecycle/osmaura-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/osmaura-lifecycle.yml
- group: operate
  title: Version 1 compatibility and deprecation notice
  type: Deprecation
  url: https://dashboard.osmaura.com/signals/docs#legacy
- group: design
  href: https://artifacts.apis.io/osmaura/conformance/osmaura-conformance.yml
  title: ''
  type: Conformance
  url: conformance/osmaura-conformance.yml
- group: design
  href: https://artifacts.apis.io/osmaura/data-model/osmaura-data-model.yml
  title: ''
  type: DataModel
  url: data-model/osmaura-data-model.yml
- group: agent
  href: https://artifacts.apis.io/osmaura/skills/_index.yml
  title: ''
  type: AgentSkill
  url: skills/_index.yml
- group: agent
  href: https://artifacts.apis.io/osmaura/llms/osmaura-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/osmaura-llms.txt
- group: operate
  href: https://artifacts.apis.io/osmaura/deprecation/osmaura-deprecation-policy.yml
  title: ''
  type: DeprecationSchedule
  url: deprecation/osmaura-deprecation-policy.yml
created: '2026-07-17'
description: Osmaura is a Y Combinator (Summer 2026) startup building opportunity intelligence for corporate law firms. It monitors public web signals, the government record, and a firm's own context to identify companies approaching a legal need before they begin looking for outside counsel, then briefs the right partner on why the moment may matter. Coverage centers on regulatory change, market movement such as hiring and funding, litigation activity, and company milestones, mapped to practice areas including immigration, startups, and commercial litigation. Osmaura ships a production REST API — the Osmaura Prospect API — documented publicly with an OpenAPI 3.1 definition. It returns dated, human-reviewed "editions" of ranked prospect dossiers that deliberately keep source-backed data separate from analyst conclusions, and every government-derived record carries an official link, a reproducible record locator, and a data-through date. Access is bearer-key authenticated, scoped to one organization,
  gated behind a $1,000/month plan, and reached through a private invitation link. Founded by MIT graduates Kali Abeje and Jity Woldemichael.
finops:
- has_sources: true
  method: derived
  name: Osmaura Finops
  primary_unit: organization
  service_category: ''
  slug: osmaura-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/osmaura.png
layout: provider
modified: '2026-08-14'
name: Osmaura
nav: Providers
network: true
overview: 'Osmaura publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Prospect Editions API, Prospects API, Signal Editions API, and 1 more. Tagged areas include Company, Legal, Legal Tech, Artificial Intelligence, and Sales Enablement.


  The Osmaura catalog on APIs.io includes 1 Spectral governance ruleset.


  Osmaura''s developer surface includes authentication, signup flow, support, documentation, API reference, getting-started guide, pricing, and 17 more developer resources.'
plans:
- name: Osmaura Plans Pricing
  plan_count: 1
  slug: osmaura-plans-pricing
- name: Osmaura Price Estimates
  plan_count: 0
  slug: osmaura-price-estimates
random_paper: 0
rate_limits:
- limit_count: 0
  name: Osmaura Rate Limits
  slug: osmaura-rate-limits
rules:
- authorship: generated
  effective_rule_count: 84
  extends:
  - spectral:oas
  name: Osmaura API Rules
  rule_count: 43
  severity_counts:
    error: 39
    hint: 0
    info: 1
    warn: 3
  slug: osmaura-rules
score:
  band: developing
  composite: 45.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.42
      facet: regulatory
      mean: 13.3
      score: 10.5
      weight: 0.15
    base: 45.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 45.14
  coverage:
    artifact_dirs: 30
    catalog_earned: 52.5
    catalog_earned_first_party: 8.0
    catalog_gap: 62.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 18.2
    contract_quality: 59.8
    developer_ergonomics: 55.2
    discoverability: 73.2
    operational_transparency: 11.9
  previous_composite: 45.1
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 100.0
      total: 4
    mcp: derived
    skills: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 10.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/osmaura/osmaura-2026-08-07T191010.png
security:
- kind: authentication
  name: Osmaura Authentication
  slug: osmaura-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Osmaura Domain Security
  slug: osmaura-domain-security
  summary_line: TLSv1.3 · DMARC
skill_count: 2
skills:
- name: Retrieve the latest Osmaura prospect edition
  slug: osmaura-retrieve-prospect-edition
  url: https://artifacts.apis.io/osmaura/skills/osmaura-retrieve-prospect-edition.md
- name: Track new Osmaura editions and diff them
  slug: osmaura-track-new-editions
  url: https://artifacts.apis.io/osmaura/skills/osmaura-track-new-editions.md
slug: osmaura
tags:
- Company
- Legal
- Legal Tech
- Artificial Intelligence
- Sales Enablement
- Business Development
- Y Combinator
- Market Intelligence
- Data
- Government Data
- Prospecting
website: https://osmaura.com
---
