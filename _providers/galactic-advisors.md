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
- group: agent
  href: https://artifacts.apis.io/galactic-advisors/llms/galactic-advisors-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/galactic-advisors-llms.txt
- group: other
  href: https://artifacts.apis.io/galactic-advisors/hosts/galactic-advisors-hosts.yml
  title: ''
  type: Hosts
  url: hosts/galactic-advisors-hosts.yml
- group: other
  href: https://artifacts.apis.io/galactic-advisors/vendors/galactic-advisors-vendors.yml
  title: ''
  type: Vendors
  url: vendors/galactic-advisors-vendors.yml
- group: auth
  href: https://artifacts.apis.io/galactic-advisors/security/galactic-advisors-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/galactic-advisors-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://galacticsecurity.com
- group: company
  title: ''
  type: Blog
  url: https://galacticsecurity.com/blog
- group: docs
  title: ''
  type: Documentation
  url: https://galacticsecurity.com/resources/guides
- group: other
  title: ''
  type: Leadership
  url: https://galacticsecurity.com/about/team
- group: company
  title: ''
  type: Newsroom
  url: https://galacticsecurity.com/about/press
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://galacticsecurity.com/privacy
coverage:
  checked: '2026-12-16'
  detail: The provider's website presents HTML documentation without any publicly accessible OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL specifications.
  evidence:
  - status: 200
    url: https://galacticsecurity.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-16'
description: Galactic Advisors provides independent security testing and risk management services for managed service providers (MSPs) and enterprises. Their platform offers human‑led penetration testing, continuous vulnerability assessment, cyber risk management, and educational resources such as webinars and guides. The company focuses on delivering defensible security decisions, compliance support, and detailed reporting to help clients differentiate and grow their security practice.
image: https://galacticsecurity.com/hubfs/assets/share/galactic.png
layout: provider
modified: '2026-12-16'
name: Galactic Advisors
nav: Providers
network: true
overview: 'Galactic Advisors is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Security, Penetration Testing, Vulnerability Assessment, and Cyber Risk Management.


  Galactic Advisors'' developer surface includes engineering blog, documentation, and 8 more developer resources.'
random_paper: 24
score:
  band: minimal
  composite: 8.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.29
      facet: regulatory
      mean: 15.1
      score: 6.5
      weight: 0.15
    base: 9.91
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.62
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
    developer_ergonomics: 11.6
    discoverability: 58.9
    operational_transparency: 0.0
  previous_composite: 8.6
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Galactic Advisors Domain Security
  slug: galactic-advisors-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: galactic-advisors
tags:
- Company
- Security
- Penetration Testing
- Vulnerability Assessment
- Cyber Risk Management
website: https://galacticsecurity.com
---
