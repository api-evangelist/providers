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
  href: https://artifacts.apis.io/segron/hosts/segron-hosts.yml
  title: ''
  type: Hosts
  url: hosts/segron-hosts.yml
- group: other
  href: https://artifacts.apis.io/segron/vendors/segron-vendors.yml
  title: ''
  type: Vendors
  url: vendors/segron-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://segron.com/legal-info/privacy-protection/
- group: company
  title: ''
  type: Newsroom
  url: https://segron.com/category/news/
- group: company
  title: ''
  type: Blog
  url: https://segron.com/resources/blog/
- group: auth
  href: https://artifacts.apis.io/segron/security/segron-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/segron-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://segron.com
coverage:
  checked: '2026-11-30'
  detail: No OpenAPI or other machine-readable contract found at known API hosts.
  evidence:
  - status: 404
    url: https://api.segron.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-30'
description: SEGRON provides a Telecom Service Assurance and Quality of Experience (QoE) platform that offers automated active testing solutions for communication service providers. Their portfolio includes an Automated Testing Framework (ATF) and Global Service Enabler (GSE) to monitor network performance, eSIM, roaming, and customer experience across global markets, helping operators detect issues before they impact users.
image: https://segron.com/wp-content/uploads/start_featured.png
layout: provider
modified: '2026-11-30'
name: SEGRON
nav: Providers
network: true
overview: 'SEGRON is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Telecommunications, QoE, Testing, Networks, and Software-as-a-Service.


  SEGRON''s developer surface includes engineering blog and 6 more developer resources.'
random_paper: 14
score:
  band: minimal
  composite: 5.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.01
      facet: regulatory
      mean: 20.4
      score: 7.0
      weight: 0.15
    base: 7.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 5.15
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 50.0
    operational_transparency: 0.0
  previous_composite: 5.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Telecommunications
    regime_id: telecommunications
    score: 7.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: SEGRON Domain Security
  slug: segron-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: segron
tags:
- Telecommunications
- QoE
- Testing
- Networks
- Software-as-a-Service
website: https://segron.com
---
