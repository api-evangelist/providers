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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: partial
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
  score: 20.2
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: auth
  title: ''
  type: Compliance
  url: https://www.linnworks.com/security
- group: agent
  href: https://artifacts.apis.io/linnworks/llms/linnworks-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/linnworks-llms.txt
- group: auth
  href: https://artifacts.apis.io/linnworks/well-known/linnworks-api-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/linnworks-api-security.txt
- group: agent
  href: https://artifacts.apis.io/linnworks/well-known/linnworks-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/linnworks-well-known.yml
- group: other
  href: https://artifacts.apis.io/linnworks/hosts/linnworks-hosts.yml
  title: ''
  type: Hosts
  url: hosts/linnworks-hosts.yml
- group: other
  href: https://artifacts.apis.io/linnworks/vendors/linnworks-vendors.yml
  title: ''
  type: Vendors
  url: vendors/linnworks-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: http://www.linnworks.com/terms
- group: operate
  title: ''
  type: Support
  url: https://help.linnworks.com/support/home
- group: operate
  title: ''
  type: StatusPage
  url: https://status.linnworks.com/
- group: auth
  title: ''
  type: Security
  url: https://www.linnworks.com/security/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.linnworks.com/pricing/
- group: company
  title: ''
  type: Newsroom
  url: https://www.linnworks.com/news/
- group: docs
  title: ''
  type: Documentation
  url: https://developer.linnworks.com/
- group: auth
  href: https://artifacts.apis.io/linnworks/security/linnworks-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/linnworks-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/linnworks/security/linnworks-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/linnworks-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/linnworks/security/linnworks-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/linnworks-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.linnworks.com
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://docs.linnworks.com/.well-known/agent-skills/index.json
coverage:
  checked: '2026-10-14'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found at common spec endpoints on api.linnworks.com.
  evidence:
  - status: 404
    url: https://api.linnworks.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-14'
description: Linnworks provides a multichannel inventory and order management platform for small and medium-sized e‑commerce businesses. Their SaaS solution centralises inventory, automates order processing, integrates with multiple marketplaces and shipping carriers, and offers AI‑driven forecasting and reporting tools. The platform aims to help retailers scale operations across channels while reducing manual effort and errors.
image: https://www.linnworks.com/wp-content/uploads/2025/02/hero-visual-dtv2.png
layout: provider
modified: '2026-10-14'
name: Linnworks
nav: Providers
network: true
overview: 'Linnworks is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, E-Commerce, Software-as-a-Service, Inventory, and Order Management.


  Linnworks'' developer surface includes support, pricing, documentation, and 15 more developer resources.'
random_paper: 39
score:
  band: emerging
  composite: 22.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.14
      facet: regulatory
      mean: 15.1
      score: 29.4
      weight: 0.15
    base: 20.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.65
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.2
    discoverability: 67.9
    operational_transparency: 28.6
  previous_composite: 22.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 29.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/linnworks/linnworks-2026-11-03T134920.png
security:
- kind: domain-security
  name: Linnworks Domain Security
  slug: linnworks-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Linnworks Vulnerability Disclosure
  slug: linnworks-vulnerability-disclosure
  summary_line: no policy recorded
- kind: trust-center
  name: Linnworks Trust Center
  slug: linnworks-trust-center
  summary_line: ISO 27001, GDPR
slug: linnworks
tags:
- Company
- E-Commerce
- Software-as-a-Service
- Inventory
- Order Management
website: https://www.linnworks.com
---
