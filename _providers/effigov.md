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
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: auth
  title: ''
  type: Compliance
  url: https://www.effigov.com/trust
- group: design
  href: https://artifacts.apis.io/effigov/conformance/effigov-conformance.yml
  title: ''
  type: Conformance
  url: conformance/effigov-conformance.yml
- group: agent
  href: https://artifacts.apis.io/effigov/llms/effigov-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/effigov-llms.txt
- group: other
  href: https://artifacts.apis.io/effigov/hosts/effigov-hosts.yml
  title: ''
  type: Hosts
  url: hosts/effigov-hosts.yml
- group: build
  href: https://artifacts.apis.io/effigov/integrations/effigov-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/effigov-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/effigov/vendors/effigov-vendors.yml
  title: ''
  type: Vendors
  url: vendors/effigov-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://www.effigov.com
- group: company
  title: ''
  type: Blog
  url: https://www.effigov.com/blog
- group: company
  title: ''
  type: Newsroom
  url: https://www.effigov.com/news
- group: start
  title: ''
  type: Login
  url: https://dashboard.effigov.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.effigov.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.effigov.com/privacy
- group: auth
  title: ''
  type: Security
  url: https://www.effigov.com/trust
- group: company
  title: ''
  type: Careers
  url: https://www.effigov.com/careers
- group: company
  title: ''
  type: LinkedIn
  url: https://linkedin.com/company/effigov
- group: auth
  href: https://artifacts.apis.io/effigov/security/effigov-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/effigov-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/effigov/security/effigov-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/effigov-domain-security.yml
created: '2026-12-15'
description: 'EffiGov (EffiGov Inc.) builds federated voice AI for local government: one AI phone agent per department answers resident 311 and constituent calls 24/7 in 30+ languages, files service requests, performs GIS and permit-status lookups, and warm-transfers callers to staff with the conversation attached, with live call monitoring, continuous QA and every call recorded. The company is backed by Y Combinator; integrations with municipal systems are built during deployment, and no public developer API documentation is published.'
image: https://www.effigov.com/images/effigov-logo.png
layout: provider
modified: '2026-12-15'
name: EffiGov
nav: Providers
network: true
overview: 'EffiGov is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Voice AI, Government, and GovTech.


  EffiGov''s developer surface includes engineering blog and 16 more developer resources.'
plans:
- name: EffiGov Plans Pricing
  plan_count: 0
  slug: effigov-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 0
  name: EffiGov Rate Limits
  slug: effigov-rate-limits
score:
  band: emerging
  composite: 17.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.7
      facet: regulatory
      mean: 13.3
      score: 24.6
      weight: 0.15
    base: 15.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.18
  coverage:
    artifact_dirs: 13
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 3.1
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 57.1
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.1
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 24.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: EffiGov Domain Security
  slug: effigov-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: EffiGov Trust Center
  slug: effigov-trust-center
  summary_line: SOC 2
slug: effigov
tags:
- Company
- Artificial Intelligence
- Voice AI
- Government
- GovTech
- Local Government
- Call Center
- '311'
website: https://www.effigov.com
---
