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
api_count: 1
apis:
- description: DevDome Stats API providing analytics reports.
  name: Stats API
  slug: stats-api
artifact_total: 6
common:
- group: commercial
  href: https://artifacts.apis.io/devdome-com/plans/devdome-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/devdome-com-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/devdome-com/changelog/devdome-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/devdome-com-changelog.yml
- group: auth
  title: ''
  type: Compliance
  url: https://devdome.com/trust/
- group: design
  href: https://artifacts.apis.io/devdome-com/conformance/devdome-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/devdome-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/devdome-com/llms/devdome-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/devdome-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/devdome-com/well-known/devdome-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/devdome-com-security.txt
- group: agent
  href: https://artifacts.apis.io/devdome-com/well-known/devdome-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/devdome-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/devdome-com/hosts/devdome-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/devdome-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/devdome-com/vendors/devdome-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/devdome-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://devdome.com/terms-of-service/
- group: auth
  title: ''
  type: Security
  url: https://devdome.com/blog/category/security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://devdome.com/privacy-policy/
- group: commercial
  title: ''
  type: Pricing
  url: https://devdome.com/pricing/
- group: start
  title: ''
  type: Login
  url: https://devdome.com/login/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/DevDomeFamily
- group: docs
  title: ''
  type: Documentation
  url: https://devdome.com/docs/
- group: operate
  title: ''
  type: ChangeLog
  url: https://devdome.com/changelog/
- group: company
  title: ''
  type: Blog
  url: https://devdome.com/blog/
- group: docs
  title: ''
  type: APIReference
  url: https://devdome.com/docs/api/
- group: auth
  href: https://artifacts.apis.io/devdome-com/security/devdome-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/devdome-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/devdome-com/security/devdome-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/devdome-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/devdome-com/security/devdome-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/devdome-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://devdome.com/
created: '2026-11-05'
description: DevDome provides cookieless website analytics that separates human visitors from bots, offering free WordPress plugins, a Stats API, an MCP server, and various free tools. Their platform supports analytics for any site without tracking cookies, delivering real‑time insights and protecting privacy. Used on over 57 sites, DevDome emphasizes privacy‑first data collection and offers a suite of plugins to integrate seamlessly with WordPress.
finops:
- has_sources: true
  method: derived
  name: DevDome Finops
  primary_unit: subscription
  service_category: ''
  slug: devdome-com-finops
  template: false
image: https://devdome.com/og/site/home.png
layout: provider
modified: '2026-11-05'
name: DevDome
nav: Providers
network: true
overview: 'DevDome is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Analytics, Privacy, WordPress, MCP, and Statistics.


  DevDome''s developer surface includes changelog, pricing, documentation, engineering blog, API reference, and 18 more developer resources.'
plans:
- name: DevDome Plans Pricing
  plan_count: 4
  slug: devdome-com-plans-pricing
random_paper: 24
score:
  band: thin
  composite: 36.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.08
      facet: regulatory
      mean: 15.1
      score: 35.6
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 34.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 36.69
  coverage:
    artifact_dirs: 20
    catalog_earned: 52.0
    catalog_earned_first_party: 12.0
    catalog_gap: 63.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 80.9
    contract_governance: 4.5
    contract_quality: 7.1
    developer_ergonomics: 18.6
    discoverability: 83.9
    operational_transparency: 28.6
  previous_composite: 36.7
  provenance:
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 35.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: DevDome Domain Security
  slug: devdome-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: DevDome Vulnerability Disclosure
  slug: devdome-com-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: DevDome Trust Center
  slug: devdome-com-trust-center
  summary_line: trust center published
slug: devdome-com
tags:
- Analytics
- Privacy
- WordPress
- MCP
- Statistics
website: https://devdome.com/
---
