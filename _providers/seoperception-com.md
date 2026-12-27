---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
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
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: derived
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
  score: 25.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: SEO Perception Agentic Access
  operation_count: 2
  slug: seoperception-com-agentic-access
  summary_line: 2 operations · 1 acting
api_count: 1
apis:
- description: Machine-readable service description for selected public endpoints exposed by SEO Perception.
  name: SEO Perception API
  slug: seo-perception-api
artifact_total: 6
common:
- group: agent
  href: https://artifacts.apis.io/seoperception-com/agentic-access/seoperception-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/seoperception-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/seoperception-com/plans/seoperception-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/seoperception-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/seoperception-com/rules/seoperception-com-rules.yml
  title: ''
  type: Spectral
  url: rules/seoperception-com-rules.yml
- group: operate
  href: https://artifacts.apis.io/seoperception-com/changelog/seoperception-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/seoperception-com-changelog.yml
- group: auth
  href: https://artifacts.apis.io/seoperception-com/authentication/seoperception-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/seoperception-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/seoperception-com/errors/seoperception-com-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/seoperception-com-problem-types.yml
- group: design
  href: https://artifacts.apis.io/seoperception-com/conformance/seoperception-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/seoperception-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/seoperception-com/llms/seoperception-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/seoperception-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/seoperception-com/well-known/seoperception-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/seoperception-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/seoperception-com/hosts/seoperception-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/seoperception-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/seoperception-com/vendors/seoperception-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/seoperception-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://seoperception.com/terms
- group: operate
  title: ''
  type: Support
  url: https://seoperception.com/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://seoperception.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://seoperception.com/pricing
- group: start
  title: ''
  type: Login
  url: https://seoperception.com/login
- group: docs
  title: ''
  type: Documentation
  url: https://seoperception.com/docs
- group: operate
  title: ''
  type: ChangeLog
  url: https://seoperception.com/changelog
- group: company
  title: ''
  type: Blog
  url: https://seoperception.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://seoperception.com/docs/mcp-for-cursor
- group: auth
  href: https://artifacts.apis.io/seoperception-com/security/seoperception-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/seoperception-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://seoperception.com/
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: null
    url: https://seoperception.com/openapi.json
  - status: 401
    url: https://seoperception.com/mcp
  - status: 200
    url: https://seoperception.com/
  reason: partner-login
  state: gated
created: '2026-11-24'
description: SEO Perception provides AI‑enhanced SEO auditing by combining Google Search Console data with site crawls to generate prioritized fix lists. The platform offers a dashboard, AI‑driven discoverability, and tools like JSON‑LD generators, helping website owners improve rankings without manual spreadsheet analysis. Founded by SEO veteran Lars Koudal, the service targets marketers and developers seeking automated, actionable SEO insights.
image: https://seoperception.com/images/home-hero-og-1200w.jpg
layout: provider
modified: '2026-11-24'
name: SEO Perception
nav: Providers
network: true
overview: 'SEO Perception is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include SEO, Artificial Intelligence, Marketing, Analytics, and Automation.


  The SEO Perception catalog on APIs.io includes 1 Spectral governance ruleset.


  SEO Perception''s developer surface includes changelog, authentication, support, pricing, documentation, engineering blog, getting-started guide, and 15 more developer resources.'
plans:
- name: SEO Perception Plans Pricing
  plan_count: 4
  slug: seoperception-com-plans-pricing
random_paper: 12
rules:
- authorship: generated
  effective_rule_count: 64
  extends:
  - spectral:oas
  name: SEO Perception API Rules
  rule_count: 23
  severity_counts:
    error: 21
    hint: 0
    info: 1
    warn: 1
  slug: seoperception-com-rules
score:
  band: thin
  composite: 33.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.66
      facet: regulatory
      mean: 15.1
      score: 19.5
      weight: 0.15
    base: 32.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.33
  coverage:
    artifact_dirs: 18
    catalog_earned: 53.5
    catalog_earned_first_party: 12.0
    catalog_gap: 61.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 39.5
    discoverability: 83.9
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 33.3
  provenance:
    agentic_access: derived
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: SEO Perception Authentication
  slug: seoperception-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: SEO Perception Domain Security
  slug: seoperception-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: seoperception-com
tags:
- SEO
- Artificial Intelligence
- Marketing
- Analytics
- Automation
website: https://seoperception.com/
---
