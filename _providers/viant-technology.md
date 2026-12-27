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
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/viant-technology/vendors/viant-technology-vendors.yml
  title: ''
  type: Vendors
  url: vendors/viant-technology-vendors.yml
- group: auth
  href: https://artifacts.apis.io/viant-technology/well-known/viant-technology-status-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/viant-technology-status-security.txt
- group: agent
  href: https://artifacts.apis.io/viant-technology/well-known/viant-technology-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/viant-technology-well-known.yml
- group: other
  href: https://artifacts.apis.io/viant-technology/hosts/viant-technology-hosts.yml
  title: ''
  type: Hosts
  url: hosts/viant-technology-hosts.yml
- group: operate
  title: ''
  type: Support
  url: https://help.viantinc.com/hc/en-us
- group: operate
  title: ''
  type: StatusPage
  url: https://status.viantinc.com/
- group: auth
  title: ''
  type: Security
  url: https://www.viantinc.com/company/security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.viantinc.com/privacy-center/
- group: company
  title: ''
  type: Newsroom
  url: https://www.viantinc.com/company/news/
- group: other
  title: ''
  type: Leadership
  url: https://www.viantinc.com/company/team/
- group: company
  title: ''
  type: Blog
  url: https://www.viantinc.com/insights/blog/
- group: docs
  title: ''
  type: Documentation
  url: https://help.viantinc.com/
- group: auth
  href: https://artifacts.apis.io/viant-technology/security/viant-technology-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/viant-technology-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.viantinc.com
- group: other
  href: https://artifacts.apis.io/viant-technology/privacy/viant-technology-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/viant-technology-privacy-policy.yml
coverage:
  checked: '2026-10-14'
  detail: API endpoints require authentication, returning 401 for OpenAPI and GraphQL discovery.
  evidence:
  - status: 401
    url: https://api.viantinc.com/graphql
  reason: partner-login
  state: gated
created: '2026-10-14'
description: Viant Technology provides a digital advertising technology platform that combines data-driven audience targeting, programmatic buying, and AI-powered optimization. Their solutions include a Demand Side Platform (DSP), identity resolution, household ID technology, and a data platform for omnichannel marketing across TV, audio, display, and mobile. The company serves advertisers and agencies seeking to reach consumers efficiently through advanced analytics and machine learning.
image: https://s49695.pcdn.co/wp-content/uploads/2024/04/Image-of-a-woman-on-Connected-TV-Home-Preview-Image-Hard-Light-Optimized.jpg
layout: provider
modified: '2026-10-14'
name: Viant Technology
nav: Providers
network: true
overview: 'Viant Technology is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Advertising, Marketing, Technology, DSP, and Artificial Intelligence.


  Viant Technology''s developer surface includes support, engineering blog, documentation, and 12 more developer resources.'
random_paper: 35
score:
  band: emerging
  composite: 15.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.27
      facet: regulatory
      mean: 15.1
      score: 16.9
      weight: 0.15
    base: 15.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.43
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 62.5
    operational_transparency: 23.8
  previous_composite: 15.4
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/viant-technology/viant-technology-2026-11-03T145804.png
security:
- kind: domain-security
  name: Viant Technology Domain Security
  slug: viant-technology-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: viant-technology
tags:
- Advertising
- Marketing
- Technology
- DSP
- Artificial Intelligence
website: https://www.viantinc.com
---
