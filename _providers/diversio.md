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
- group: build
  href: https://artifacts.apis.io/diversio/integrations/diversio-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/diversio-integration-edges.yml
- group: commercial
  href: https://artifacts.apis.io/diversio/plans/diversio-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/diversio-plans-pricing.yml
- group: auth
  title: ''
  type: Compliance
  url: https://trust.diversio.com/
- group: agent
  href: https://artifacts.apis.io/diversio/llms/diversio-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/diversio-llms.txt
- group: agent
  href: https://artifacts.apis.io/diversio/well-known/diversio-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/diversio-well-known.yml
- group: other
  href: https://artifacts.apis.io/diversio/hosts/diversio-hosts.yml
  title: ''
  type: Hosts
  url: hosts/diversio-hosts.yml
- group: other
  href: https://artifacts.apis.io/diversio/vendors/diversio-vendors.yml
  title: ''
  type: Vendors
  url: vendors/diversio-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://docs.diversio.com/
- group: auth
  href: https://artifacts.apis.io/diversio/security/diversio-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/diversio-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/diversio/security/diversio-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/diversio-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://diversio.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://diversio.com/company/pricing/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://diversio.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://diversio.com/terms-and-conditions/
- group: company
  title: ''
  type: Blog
  url: https://diversio.com/resources/
- group: operate
  title: ''
  type: Support
  url: https://diversio.com/contact-us/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/diversioglobal/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@diversioglobal/
coverage:
  checked: '2026-12-15'
  detail: Diversio publishes no API reference, OpenAPI/AsyncAPI/GraphQL contract or developer portal; diversio.com and dashboard.diversio.com serve no spec, docs.diversio.com 302s to a Google sign-in for a private knowledge base, api.diversio.com does not answer, and the DiversioTeam GitHub org holds only infrastructure/tooling repos with no contract files.
  evidence:
  - status: 200
    url: https://diversio.com/
  - status: 302
    url: https://docs.diversio.com/
  - status: 200
    url: https://dashboard.diversio.com/
  - status: 403
    url: https://diversio.com/mcp
  reason: no-developer-program
  state: none
created: '2026-12-15'
description: Diversio is a people intelligence, culture and DEI (diversity, equity and inclusion) platform that helps HR and people leaders measure workplace inclusion through anonymous employee surveys, HRIS integrations, peer benchmarking and prioritized recommendations, track employee engagement with its Optimo product, and act through HRPA-accredited inclusion and leadership training and strategic consulting. Its customer dashboard is a private web application; no public developer API or API documentation is published on diversio.com (docs.diversio.com redirects to a Google sign-in for a private knowledge base). Backed by First Round Capital.
image: https://diversio.com/images/og/diversio-default-og.png
layout: provider
modified: '2026-12-15'
name: Diversio
nav: Providers
network: true
overview: 'Diversio is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, People Analytics, DEI, HR Technology, and Employee Engagement.


  Diversio''s developer surface includes documentation, pricing, engineering blog, support, YouTube channel, and 13 more developer resources.'
plans:
- name: Diversio Plans Pricing
  plan_count: 14
  slug: diversio-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 0
  name: Diversio Rate Limits
  slug: diversio-rate-limits
score:
  band: emerging
  composite: 21.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.16
      facet: regulatory
      mean: 15.1
      score: 16.2
      weight: 0.15
    base: 21.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.73
  coverage:
    artifact_dirs: 11
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 1.7
  facets:
    access_clarity: 63.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 20.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Diversio Domain Security
  slug: diversio-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Diversio Trust Center
  slug: diversio-trust-center
  summary_line: SOC 2
slug: diversio
tags:
- Company
- People Analytics
- DEI
- HR Technology
- Employee Engagement
- Workplace Inclusion
- Training
website: https://diversio.com/
---
