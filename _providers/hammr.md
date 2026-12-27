---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
    protected_resource_metadata: false
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.1
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/hammr/llms/hammr-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/hammr-llms.txt
- group: other
  href: https://artifacts.apis.io/hammr/hosts/hammr-hosts.yml
  title: ''
  type: Hosts
  url: hosts/hammr-hosts.yml
- group: build
  href: https://artifacts.apis.io/hammr/integrations/hammr-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/hammr-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/hammr/vendors/hammr-vendors.yml
  title: ''
  type: Vendors
  url: vendors/hammr-vendors.yml
- group: company
  title: ''
  type: Website
  url: https://www.hammr.com
- group: auth
  href: https://artifacts.apis.io/hammr/security/hammr-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/hammr-domain-security.yml
- group: company
  title: ''
  type: Blog
  url: https://www.hammr.com/blog
- group: start
  title: ''
  type: Login
  url: https://app.hammr.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.hammr.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.hammr.com/privacy-policy
- group: other
  title: ''
  type: Leadership
  url: https://www.hammr.com/team
- group: company
  title: ''
  type: About
  url: https://www.hammr.com/about-us
- group: build
  title: ''
  type: Integrations
  url: https://www.hammr.com/integrations
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/hammr/
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/channel/UCuQ3xjp_OY-GKuYd3MyhB1Q
created: '2026-12-16'
description: Hammr is construction software for specialty contractors that runs payroll, prevailing wage and certified payroll, union payroll, HR, benefits administration, time tracking, job costing, scheduling and crew messaging in one platform, with a web back office (app.hammr.com) and iOS and Android mobile apps used by field crews. Founded by the son of a drywall contractor and backed by Y Combinator, it targets contractors moving off generic payroll providers such as ADP, Paychex and Gusto.
image: https://cdn.ploy.ai/13ad2a4d-bf59-4317-a445-7110b7997eb6/user/878243bc-slurp-6595c706593bb75062fd263f-hammr-20logo-20-orange-20-1-.webp
layout: provider
modified: '2026-12-16'
name: Hammr
nav: Providers
network: true
overview: 'Hammr is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Construction, Payroll, Certified Payroll, and Prevailing Wage.


  Hammr''s developer surface includes engineering blog, YouTube channel, and 13 more developer resources.'
plans:
- name: Hammr Plans Pricing
  plan_count: 0
  slug: hammr-plans-pricing
random_paper: 13
rate_limits:
- limit_count: 0
  name: Hammr Rate Limits
  slug: hammr-rate-limits
score:
  band: minimal
  composite: 10.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.29
      facet: regulatory
      mean: 18.8
      score: 10.2
      weight: 0.15
    base: 11.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.42
  coverage:
    artifact_dirs: 11
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 1.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.4
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Employment & Payroll
    regime_id: employment_payroll
    score: 10.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Hammr Domain Security
  slug: hammr-domain-security
  summary_line: TLSv1.3 · DMARC
slug: hammr
tags:
- Company
- Construction
- Payroll
- Certified Payroll
- Prevailing Wage
- Human Resources
- Time Tracking
- Job Costing
- Scheduling
website: https://www.hammr.com
---
