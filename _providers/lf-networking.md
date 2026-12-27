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
    agent_skills: partial
    agentic_access: false
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.2
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Programmatic access to LF Networking project resources, APIs, and open networking infrastructure tools.
  name: LF Networking API
  slug: lf-networking-api
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/lf-networking/plans/lf-networking-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/lf-networking-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/lf-networking/rate-limits/lf-networking-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/lf-networking-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/lf-networking/finops/lf-networking-finops.yml
  title: ''
  type: FinOps
  url: finops/lf-networking-finops.yml
- group: company
  title: ''
  type: Website
  url: https://www.lfnetworking.org/
- group: auth
  href: https://artifacts.apis.io/lf-networking/security/lf-networking-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/lf-networking-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/lf-networking
- group: docs
  title: LF Networking Documentation
  type: Documentation
  url: https://lfnetworking.org/projects/
- group: build
  title: LF Networking GitHub
  type: GitHubOrg
  url: https://github.com/lf-networking
- group: other
  title: LF Networking Projects
  type: Projects
  url: https://lfnetworking.org/projects/
- group: company
  title: ''
  type: Blog
  url: https://lfnetworking.org/feed/
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://www.lfnetworking.org/.well-known/agent-skills/index.json
- group: agent
  title: Agent Skills Index
  type: AgentSkills
  url: https://lfnetworking.org/.well-known/agent-skills/index.json
created: '2026-03-16'
description: LF Networking is an umbrella organization under the Linux Foundation that provides the largest set of open source networking projects including ONAP, FD.io, and OPNFV. It fosters collaboration across a broad industry coalition to build an open networking stack.
finops:
- has_sources: false
  method: generated
  name: LF Networking Finops
  primary_unit: request
  service_category: API
  slug: lf-networking-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/lf-networking.png
layout: provider
modified: '2026-04-28'
name: LF Networking
nav: Providers
network: true
overview: 'LF Networking is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Linux Foundation, Networking, Open Source, and Telecommunications.


  LF Networking''s developer surface includes documentation, engineering blog, and 10 more developer resources.'
plans:
- name: LF Networking Plans Pricing
  plan_count: 3
  slug: lf-networking-plans-pricing
random_paper: 31
rate_limits:
- limit_count: 5
  name: LF Networking Rate Limits
  slug: lf-networking-rate-limits
score:
  band: minimal
  composite: 9.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.78
      facet: regulatory
      mean: 20.4
      score: 1.9
      weight: 0.15
    base: 11.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.17
  coverage:
    artifact_dirs: 8
    catalog_earned: 33.0
    catalog_earned_first_party: 0.0
    catalog_gap: 82.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 17.9
    discoverability: 55.4
    operational_transparency: 11.9
  previous_composite: 9.2
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 1.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/lf-networking/lf-networking-2026-06-20T184454.png
security:
- kind: domain-security
  name: LF Networking Domain Security
  slug: lf-networking-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: lf-networking
tags:
- Linux Foundation
- Networking
- Open Source
- Telecommunications
website: https://www.lfnetworking.org/
---
