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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: signal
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 22.2
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: commercial
  href: https://artifacts.apis.io/sitevitals-co-uk/plans/sitevitals-co-uk-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sitevitals-co-uk-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/sitevitals-co-uk/conformance/sitevitals-co-uk-conformance.yml
  title: ''
  type: Conformance
  url: conformance/sitevitals-co-uk-conformance.yml
- group: agent
  href: https://artifacts.apis.io/sitevitals-co-uk/llms/sitevitals-co-uk-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/sitevitals-co-uk-llms.txt
- group: agent
  href: https://artifacts.apis.io/sitevitals-co-uk/well-known/sitevitals-co-uk-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/sitevitals-co-uk-well-known.yml
- group: other
  href: https://artifacts.apis.io/sitevitals-co-uk/hosts/sitevitals-co-uk-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sitevitals-co-uk-hosts.yml
- group: other
  href: https://artifacts.apis.io/sitevitals-co-uk/vendors/sitevitals-co-uk-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sitevitals-co-uk-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.sitevitals.co.uk/terms-of-service
- group: auth
  title: ''
  type: Security
  url: https://www.sitevitals.co.uk/features/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.sitevitals.co.uk/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.sitevitals.co.uk/pricing
- group: start
  title: ''
  type: Login
  url: https://www.sitevitals.co.uk/login
- group: docs
  title: ''
  type: Documentation
  url: https://www.sitevitals.co.uk/docs
- group: company
  title: ''
  type: Blog
  url: https://www.sitevitals.co.uk/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://www.sitevitals.co.uk/docs/getting-started/quickstart
- group: auth
  href: https://artifacts.apis.io/sitevitals-co-uk/security/sitevitals-co-uk-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sitevitals-co-uk-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sitevitals.co.uk/
coverage:
  checked: '2026-11-25'
  detail: Documentation pages return HTML without machine‑readable OpenAPI or other specs.
  evidence:
  - status: 200
    url: https://www.sitevitals.co.uk/docs/api
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-25'
description: SiteVitals provides website intelligence and health monitoring services, offering uptime, integrity, SEO & AI visibility, performance, security, content, server and scheduled task monitoring. Founded in 2007 by 18a Productions, it serves agencies and businesses across the UK, including NHS, BBC Two and Aardman, delivering continuous insights via a unified timeline.
image: https://www.sitevitals.co.uk/images/og-image-2.webp
layout: provider
modified: '2026-11-25'
name: SiteVitals
nav: Providers
network: true
overview: 'SiteVitals is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Monitoring, Websites, SEO, and Performance.


  SiteVitals'' developer surface includes pricing, documentation, engineering blog, getting-started guide, and 12 more developer resources.'
plans:
- name: SiteVitals Plans Pricing
  plan_count: 6
  slug: sitevitals-co-uk-plans-pricing
random_paper: 20
score:
  band: thin
  composite: 28.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.54
      facet: regulatory
      mean: 15.1
      score: 25.4
      weight: 0.15
    base: 27.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.57
  coverage:
    artifact_dirs: 12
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
    developer_ergonomics: 23.3
    discoverability: 66.1
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 28.6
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
  name: SiteVitals Domain Security
  slug: sitevitals-co-uk-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: sitevitals-co-uk
tags:
- Company
- Monitoring
- Websites
- SEO
- Performance
- Security
website: https://sitevitals.co.uk/
---
