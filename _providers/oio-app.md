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
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API documentation is not publicly machine‑readable; the provider offers HTML guides and a pricing page but no OpenAPI/AsyncAPI/GraphQL spec.
  name: OIO API
  slug: oio-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/oio-app/plans/oio-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/oio-app-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/oio-app/changelog/oio-app-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/oio-app-changelog.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://oio.app/system-status
- group: design
  href: https://artifacts.apis.io/oio-app/lifecycle/oio-app-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/oio-app-lifecycle.yml
- group: design
  href: https://artifacts.apis.io/oio-app/conformance/oio-app-conformance.yml
  title: ''
  type: Conformance
  url: conformance/oio-app-conformance.yml
- group: agent
  href: https://artifacts.apis.io/oio-app/llms/oio-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/oio-app-llms.txt
- group: other
  href: https://artifacts.apis.io/oio-app/hosts/oio-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/oio-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/oio-app/vendors/oio-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/oio-app-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://oio.app/security
- group: commercial
  title: ''
  type: Pricing
  url: https://oio.app/pricing
- group: start
  title: ''
  type: Login
  url: https://oio.app/login
- group: docs
  title: ''
  type: Documentation
  url: https://oio.app/guides
- group: operate
  title: ''
  type: ChangeLog
  url: https://oio.app/changelog
- group: auth
  href: https://artifacts.apis.io/oio-app/security/oio-app-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/oio-app-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/oio-app/security/oio-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/oio-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://oio.app/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://oio.app/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://oio.app/privacy
coverage:
  checked: '2026-11-19'
  detail: Provider's documentation pages are HTML guides rendered with JavaScript, no machine‑readable spec was found.
  evidence:
  - status: 200
    url: https://oio.app/guides
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-19'
description: OIO provides a project management platform tailored for agencies and studios, offering tools for project tracking, invoicing, whiteboards, timelines, and client collaboration. It supports multiple currencies, AI-assisted features, and secure data storage in the EU, with a free tier and paid plans for freelancers and teams.
image: https://oio.app/og/oio-home.jpg
layout: provider
modified: '2026-11-19'
name: OIO
nav: Providers
network: true
overview: 'OIO is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Project Management, Agency, Studio, and Collaboration.


  OIO''s developer surface includes changelog, pricing, documentation, and 15 more developer resources.'
plans:
- name: OIO Plans Pricing
  plan_count: 4
  slug: oio-app-plans-pricing
random_paper: 13
score:
  band: thin
  composite: 29.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.54
      facet: regulatory
      mean: 15.1
      score: 25.4
      weight: 0.15
    base: 27.77
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 29.31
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
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 64.3
    operational_transparency: 38.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 29.3
  provenance:
    conformance: first-party
    mcp: derived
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
  name: OIO Domain Security
  slug: oio-app-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: OIO Vulnerability Disclosure
  slug: oio-app-vulnerability-disclosure
  summary_line: no policy recorded
slug: oio-app
tags:
- Company
- Project Management
- Agency
- Studio
- Collaboration
- Invoicing
website: https://oio.app/
---
