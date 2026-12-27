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
  href: https://artifacts.apis.io/superiorpress/hosts/superiorpress-hosts.yml
  title: ''
  type: Hosts
  url: hosts/superiorpress-hosts.yml
- group: other
  href: https://artifacts.apis.io/superiorpress/vendors/superiorpress-vendors.yml
  title: ''
  type: Vendors
  url: vendors/superiorpress-vendors.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/superiorpress
- group: auth
  href: https://artifacts.apis.io/superiorpress/security/superiorpress-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/superiorpress-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.superiorpress.com
- group: company
  title: ''
  type: Blog
  url: https://www.superiorpress.com/blog
- group: other
  title: ''
  type: Resources
  url: https://www.superiorpress.com/resources
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.superiorpress.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.superiorpress.com/privacy-policy
coverage:
  checked: '2026-11-26'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was discovered despite probing known API hosts and documentation pages.
  evidence:
  - status: 0
    url: https://api.superiorpress.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-26'
description: Superior Press provides treasury and cash management solutions for banks and businesses, offering products such as smart safes, check scanners, cash counters, and remote deposit capture. Their services include risk and compliance management, technical assistance, and merger support. The company emphasizes secure, compliant financial operations and offers resources like case studies, white papers, and a product catalog to help clients optimize cash handling and treasury processes.
image: https://www.superiorpress.com/hubfs/Screenshot%202022-11-22%20112545-1.png
layout: provider
modified: '2026-11-26'
name: Superior Press
nav: Providers
network: true
overview: 'Superior Press is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Treasury, Cash Management, Banking Solutions, and Financial Services.


  Superior Press'' developer surface includes engineering blog and 8 more developer resources.'
random_paper: 6
score:
  band: minimal
  composite: 7.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.76
      facet: regulatory
      mean: 20.4
      score: 8.7
      weight: 0.15
    base: 9.3
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.55
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 4.8
  previous_composite: 7.5
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 8.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Superior Press Domain Security
  slug: superiorpress-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: superiorpress
tags:
- Company
- Treasury
- Cash Management
- Banking Solutions
- Financial Services
website: https://www.superiorpress.com
---
