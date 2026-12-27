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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: DDN provides high‑performance storage solutions and data‑intelligence platforms. API documentation is listed under the Guides section.
  name: DDN API
  slug: ddn-api
artifact_total: 3
common:
- group: auth
  title: ''
  type: Security
  url: https://clarity.com/vdp
- group: other
  href: https://artifacts.apis.io/datadirect-networks/hosts/datadirect-networks-hosts.yml
  title: ''
  type: Hosts
  url: hosts/datadirect-networks-hosts.yml
- group: other
  href: https://artifacts.apis.io/datadirect-networks/vendors/datadirect-networks-vendors.yml
  title: ''
  type: Vendors
  url: vendors/datadirect-networks-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://www.ddn.com/news/
- group: other
  title: ''
  type: Leadership
  url: https://www.ddn.com/leadership/
- group: auth
  href: https://artifacts.apis.io/datadirect-networks/security/datadirect-networks-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/datadirect-networks-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/datadirect-networks/security/datadirect-networks-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/datadirect-networks-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.ddn.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.ddn.com/resources/guides/
- group: company
  title: ''
  type: Blog
  url: https://www.ddn.com/blog/
- group: operate
  title: ''
  type: Support
  url: https://www.ddn.com/support/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.ddn.com/privacy-policy/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.ddn.com/website-terms-of-use/
coverage:
  checked: '2026-11-30'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found on the provider's hosts.
  evidence:
  - status: 0
    url: https://api.ddn.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-30'
description: DataDirect Networks (DDN) provides high‑performance storage solutions and data‑intelligence platforms for AI, HPC, cloud and enterprise workloads. Their portfolio includes HyperPOD™ AI data platforms, AI400X series, Infinia, EXAScaler, Horizon, and IndustrySync, serving industries such as automotive, energy, financial services, healthcare, media, and more. DDN focuses on delivering scalable, secure, and performant storage infrastructure for modern data‑intensive applications.
image: https://www.ddn.com/wp-content/uploads/2024/08/ddn-homepage-featured-image-1200x628-1.png
layout: provider
modified: '2026-11-30'
name: Datadirect Networks
nav: Providers
network: true
overview: 'Datadirect Networks is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Storage, Artificial Intelligence, HPC, and Cloud.


  Datadirect Networks'' developer surface includes documentation, engineering blog, support, and 10 more developer resources.'
random_paper: 23
score:
  band: emerging
  composite: 14.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.63
      facet: regulatory
      mean: 15.1
      score: 19.3
      weight: 0.15
    base: 13.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.6
  coverage:
    artifact_dirs: 10
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 60.7
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.6
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/datadirect-networks/datadirect-networks-2026-12-08T201653.png
security:
- kind: domain-security
  name: Datadirect Networks Domain Security
  slug: datadirect-networks-domain-security
  summary_line: TLSv1.3 · DMARC
- kind: vulnerability-disclosure
  name: Datadirect Networks Vulnerability Disclosure
  slug: datadirect-networks-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: datadirect-networks
tags:
- Company
- Storage
- Artificial Intelligence
- HPC
- Cloud
- Enterprise
website: https://www.ddn.com/
---
