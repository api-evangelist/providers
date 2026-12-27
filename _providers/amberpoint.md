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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: other
  href: https://artifacts.apis.io/amberpoint/hosts/amberpoint-hosts.yml
  title: ''
  type: Hosts
  url: hosts/amberpoint-hosts.yml
- group: other
  title: Oracle
  type: ParentCompany
  url: https://apis.io/providers/oracle/
- group: auth
  href: https://artifacts.apis.io/amberpoint/security/amberpoint-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amberpoint-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://amberpoint.com
coverage:
  checked: '2026-11-25'
  detail: AmberPoint was absorbed into Oracle in 2010; http://www.amberpoint.com now 301s to oracle.com/amberpoint/index.html which lands on Oracle SOA Suite, and amberpoint.com/api.amberpoint.com serve nothing over HTTPS.
  evidence:
  - status: 301
    url: http://www.amberpoint.com
  - status: 0
    url: https://amberpoint.com
  - status: 200
    url: https://www.oracle.com/amberpoint/index.html
  reason: defunct
  state: none
created: '2026-07-17'
description: AmberPoint was an enterprise software company founded in 2001 that provided runtime management, monitoring, and governance solutions for Service-Oriented Architecture (SOA) and distributed web-services applications. Its products let organizations discover, secure, monitor, and enforce policy across complex multi-application business processes and message flows, and competed in the SOA management space alongside vendors integrated into enterprise middleware stacks. AmberPoint was acquired by Oracle on February 8, 2010, with its technology folded into Oracle Fusion Middleware and Oracle Enterprise Manager. The company no longer operates independently; the amberpoint.com domain is held by Oracle and no longer serves a public developer surface. This profile is retained in the API Evangelist network as a historical portfolio-lead record surfaced from a venture-capital portfolio.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/amberpoint.png
layout: provider
modified: '2026-11-25'
name: Amberpoint
nav: Providers
network: true
overview: Amberpoint is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, SOA, API Management, Governance, and Middleware.
random_paper: 33
score:
  band: minimal
  composite: 3.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.85
      facet: regulatory
      mean: 15.1
      score: 2.8
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.98
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 3.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Amberpoint Domain Security
  slug: amberpoint-domain-security
  summary_line: DMARC
slug: amberpoint
tags:
- Company
- SOA
- API Management
- Governance
- Middleware
- Web Services
- Enterprise
- Acquired
website: https://amberpoint.com
---
