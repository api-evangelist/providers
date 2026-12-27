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
  band: agent-aware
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 5.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/stratioautomotive-com/llms/stratioautomotive-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/stratioautomotive-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/stratioautomotive-com/well-known/stratioautomotive-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/stratioautomotive-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/stratioautomotive-com/hosts/stratioautomotive-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/stratioautomotive-com-hosts.yml
- group: build
  href: https://artifacts.apis.io/stratioautomotive-com/integrations/stratioautomotive-com-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/stratioautomotive-com-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/stratioautomotive-com/vendors/stratioautomotive-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/stratioautomotive-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/stratioautomotive-com/security/stratioautomotive-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/stratioautomotive-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://stratioautomotive.com/
- group: company
  title: ''
  type: Blog
  url: https://www.stratioautomotive.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.stratioautomotive.com/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.stratioautomotive.com/privacy-policy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.stratioautomotive.com/terms-conditions
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/stratio-automotive
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://www.stratioautomotive.com/privacy-policy
coverage:
  checked: '2026-12-23'
  detail: Stratio's integrations page says it provides API access to condition data, diagnostic outputs and fleet-level reliability signals, but no API reference, docs host or contract is published on stratioautomotive.com -- access is arranged per deployment through a sales briefing.
  evidence:
  - status: 200
    url: https://www.stratioautomotive.com/integrations
  - status: 200
    url: https://www.stratioautomotive.com/pricing
  - status: 200
    url: https://www.stratioautomotive.com/llms.txt
  reason: customer-only-docs
  state: gated
created: '2026-12-23'
description: Stratio provides reliability intelligence software for public transport operators, delivering continuous diagnostic AI that monitors vehicle condition in real time, predicts faults, recommends maintenance actions, and validates repairs across diesel, CNG, hybrid, battery electric, and hydrogen bus fleets. It integrates with CMMS/EAM systems, Power BI and AI assistants, and states it provides API access to condition data, diagnostic outputs and fleet-level reliability signals for customers, though no public API documentation is published.
image: https://cdn.prod.website-files.com/6a4e1bc2c8e38f7b362214e0/6aabaece1fe8e6775ae28330_open-graph-image.png
layout: provider
modified: '2026-12-23'
name: Stratio
nav: Providers
network: true
overview: 'Stratio is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Public Transport, Diagnostic AI, Maintenance, Telematics, and Reliability.


  Stratio''s developer surface includes engineering blog, pricing, and 11 more developer resources.'
plans:
- name: Stratio Plans Pricing
  plan_count: 0
  slug: stratioautomotive-com-plans-pricing
random_paper: 39
rate_limits:
- limit_count: 0
  name: Stratio Rate Limits
  slug: stratioautomotive-com-rate-limits
score:
  band: emerging
  composite: 12.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.1
      facet: regulatory
      mean: 15.1
      score: 14.4
      weight: 0.15
    base: 12.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.69
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 66.1
    operational_transparency: 4.8
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Stratio Domain Security
  slug: stratioautomotive-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: stratioautomotive-com
tags:
- Public Transport
- Diagnostic AI
- Maintenance
- Telematics
- Reliability
- Predictive Maintenance
- Fleet Management
website: https://stratioautomotive.com/
---
