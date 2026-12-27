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
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: documented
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 24.2
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/assembly-hoa/llms/assembly-hoa-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/assembly-hoa-llms.txt
- group: agent
  href: https://artifacts.apis.io/assembly-hoa/well-known/assembly-hoa-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/assembly-hoa-well-known.yml
- group: other
  href: https://artifacts.apis.io/assembly-hoa/hosts/assembly-hoa-hosts.yml
  title: ''
  type: Hosts
  url: hosts/assembly-hoa-hosts.yml
- group: build
  href: https://artifacts.apis.io/assembly-hoa/integrations/assembly-hoa-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/assembly-hoa-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/assembly-hoa/vendors/assembly-hoa-vendors.yml
  title: ''
  type: Vendors
  url: vendors/assembly-hoa-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://dev.assemblyhoa.com/
- group: auth
  href: https://artifacts.apis.io/assembly-hoa/security/assembly-hoa-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/assembly-hoa-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.assemblyhoa.com/
- group: start
  title: ''
  type: Login
  url: https://app.assemblyhoa.com/
- group: company
  title: ''
  type: About
  url: https://www.assemblyhoa.com/about-us
- group: company
  title: ''
  type: Careers
  url: https://www.assemblyhoa.com/careers
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.assemblyhoa.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.assemblyhoa.com/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/assemblyhoa/
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/AssemblyHOA
- group: other
  title: ''
  type: YCombinator
  url: https://www.ycombinator.com/companies/assembly-hoa
created: '2026-12-09'
description: Assembly HOA Management (Assembly) is a California homeowners association management company backed by Y Combinator. It pairs experienced community managers with its own software to handle HOA finances, maintenance and board meetings for communities across California counties, with residents and boards signing in to a web app at app.assemblyhoa.com. It publishes no public developer API.
image: https://cdn.prod.website-files.com/695be82e1f6d4670c0c59d1c/6ac587537a2fe5ee9b312c64_assembly-favicon-1024.png
layout: provider
modified: '2026-12-09'
name: Assembly HOA
nav: Providers
network: true
overview: 'Assembly HOA is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, HOA Management, Property Management, Real Estate, and Community Associations.


  Assembly HOA''s developer surface includes documentation and 15 more developer resources.'
plans:
- name: Assembly HOA Plans Pricing
  plan_count: 0
  slug: assembly-hoa-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 0
  name: Assembly HOA Rate Limits
  slug: assembly-hoa-rate-limits
score:
  band: emerging
  composite: 13.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.3
      facet: regulatory
      mean: 15.1
      score: 17.1
      weight: 0.15
    base: 13.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.53
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 58.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 17.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Assembly HOA Domain Security
  slug: assembly-hoa-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: assembly-hoa
tags:
- Company
- HOA Management
- Property Management
- Real Estate
- Community Associations
- California
- Y Combinator
website: https://www.assemblyhoa.com/
---
