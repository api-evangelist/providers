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
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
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
  score: 6.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/rinsed/security/rinsed-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/rinsed-trust-center.yml
- group: agent
  href: https://artifacts.apis.io/rinsed/well-known/rinsed-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/rinsed-well-known.yml
- group: other
  href: https://artifacts.apis.io/rinsed/hosts/rinsed-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/rinsed-hosts.yml
- group: build
  href: https://artifacts.apis.io/rinsed/integrations/rinsed-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/rinsed-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/rinsed/vendors/rinsed-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/rinsed-vendors.yml
- group: auth
  href: https://artifacts.apis.io/rinsed/security/rinsed-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rinsed-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.rinsed.com
- group: company
  title: ''
  type: Blog
  url: https://www.rinsed.com/blog
- group: company
  title: ''
  type: Newsroom
  url: https://www.rinsed.com/news
- group: operate
  title: ''
  type: Support
  url: https://support.rinsed.com/hc/en-us
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.rinsed.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.rinsed.com/terms
- group: build
  title: ''
  type: Integrations
  url: https://www.rinsed.com/integrations
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/rinsed
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@PoweredByRinsed
- group: other
  title: ''
  type: Subprocessors
  url: https://trust.rinsed.com/?tab=subprocessors
- group: operate
  title: ''
  type: IncidentNotification
  url: https://www.rinsed.com/terms/dpa
- group: operate
  title: ''
  type: ContactUs
  url: https://www.rinsed.com/contact-us
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 403
    url: https://www.rinsed.com/mcp
  - status: 401
    url: https://support.rinsed.com/mcp
  - status: 200
    url: https://www.rinsed.com
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Rinsed provides AI‑powered software for car wash owners and operators to manage and grow membership programs. The platform integrates with point‑of‑sale systems and offers tools for sales, marketing, membership management, AI phone support, and analytics and reporting. It is designed to help operators engage customers, reduce churn, and increase revenue.
image: https://www.rinsed.com/hubfs/TwinDoves-(970)-690-2580-6%20(2).jpg
layout: provider
modified: '2026-12-23'
name: Rinsed
nav: Providers
network: true
overview: 'Rinsed is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Car Wash Software, Membership Management, AI Phone Support, Analytics, and Marketing.


  Rinsed''s developer surface includes engineering blog, support, YouTube channel, and 15 more developer resources.'
random_paper: 5
score:
  band: emerging
  composite: 13.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.98
      facet: regulatory
      mean: 15.1
      score: 28.3
      weight: 0.15
    base: 11.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.06
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 50.0
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 28.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Rinsed Domain Security
  slug: rinsed-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Rinsed Trust Center
  slug: rinsed-trust-center
  summary_line: trust center published
slug: rinsed
tags:
- Car Wash Software
- Membership Management
- AI Phone Support
- Analytics
- Marketing
- Sales
website: https://www.rinsed.com
---
