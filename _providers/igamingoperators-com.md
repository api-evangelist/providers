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
api_count: 0
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/igamingoperators-com/plans/igamingoperators-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/igamingoperators-com-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/igamingoperators-com/changelog/igamingoperators-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/igamingoperators-com-changelog.yml
- group: auth
  href: https://artifacts.apis.io/igamingoperators-com/authentication/igamingoperators-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/igamingoperators-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/igamingoperators-com/conformance/igamingoperators-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/igamingoperators-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/igamingoperators-com/llms/igamingoperators-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/igamingoperators-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/igamingoperators-com/well-known/igamingoperators-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/igamingoperators-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/igamingoperators-com/hosts/igamingoperators-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/igamingoperators-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/igamingoperators-com/vendors/igamingoperators-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/igamingoperators-com-vendors.yml
- group: start
  title: ''
  type: SignUp
  url: https://igamingoperators.com/register.html
- group: auth
  title: ''
  type: Security
  url: https://igamingoperators.com/security
- group: operate
  title: ''
  type: ChangeLog
  url: https://igamingoperators.com/changelog
- group: start
  title: ''
  type: GettingStarted
  url: https://igamingoperators.com/insights/connect-igaming-operators-to-claude-chatgpt
- group: auth
  href: https://artifacts.apis.io/igamingoperators-com/security/igamingoperators-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/igamingoperators-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://igamingoperators.com
- group: docs
  title: ''
  type: Documentation
  url: https://igamingoperators.com/insights
- group: commercial
  title: ''
  type: Pricing
  url: https://igamingoperators.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://igamingoperators.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://igamingoperators.com/privacy
- group: operate
  title: ''
  type: Support
  url: https://igamingoperators.com/contact
coverage:
  checked: '2026-11-22'
  detail: The provider's documentation is public HTML but no machine‑readable OpenAPI, AsyncAPI, GraphQL, or other spec is published.
  evidence:
  - status: 200
    url: https://igamingoperators.com
  - status: 200
    url: https://developers.igamingoperators.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-22'
description: iGaming Operators is a B2B market‑intelligence platform that maps the iGaming industry, providing structured, source‑backed data on operators, providers, licences, corporate networks and news. It helps teams identify opportunities early by tracking deals, licences, migrations, awards, funding rounds and senior hires across multiple jurisdictions, turning scattered online gambling information into actionable intelligence.
image: https://igamingoperators.com/assets/img/og-cover.png
layout: provider
modified: '2026-11-22'
name: iGaming Operators
nav: Providers
network: true
overview: 'iGaming Operators is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include B2B, Market Intelligence, iGaming, Data Analytics, and Gaming-Industry.


  iGaming Operators'' developer surface includes changelog, authentication, signup flow, getting-started guide, documentation, pricing, support, and 12 more developer resources.'
plans:
- name: iGaming Operators Plans Pricing
  plan_count: 4
  slug: igamingoperators-com-plans-pricing
random_paper: 7
score:
  band: thin
  composite: 32.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.71
      facet: regulatory
      mean: 15.1
      score: 26.5
      weight: 0.15
    base: 30.6
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 32.31
  coverage:
    artifact_dirs: 13
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 37.2
    discoverability: 55.4
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 32.3
  provenance:
    conformance: first-party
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
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/igamingoperators-com/igamingoperators-com-2026-12-08T220026.png
security:
- kind: authentication
  name: iGaming Operators Authentication
  slug: igamingoperators-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: iGaming Operators Domain Security
  slug: igamingoperators-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: igamingoperators-com
tags:
- B2B
- Market Intelligence
- iGaming
- Data Analytics
- Gaming-Industry
website: https://igamingoperators.com
---
