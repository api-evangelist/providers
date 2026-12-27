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
  href: https://artifacts.apis.io/fjdynamics/hosts/fjdynamics-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/fjdynamics-hosts.yml
- group: other
  href: https://artifacts.apis.io/fjdynamics/vendors/fjdynamics-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/fjdynamics-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.fjdynamics.com/terms-of-use
- group: operate
  title: ''
  type: Support
  url: https://www.fjdynamics.com/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.fjdynamics.com/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://www.fjdynamics.com/blog
- group: auth
  href: https://artifacts.apis.io/fjdynamics/security/fjdynamics-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fjdynamics-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.fjdynamics.com
coverage:
  checked: '2026-12-02'
  detail: The provider's website and API root return HTML pages with no discoverable OpenAPI, GraphQL, AsyncAPI, gRPC, or WSDL specifications.
  evidence:
  - status: 200
    url: https://www.fjdynamics.com
  - status: 0
    url: https://api.fjdynamics.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-02'
description: Fjdynamics is a global provider of advanced agricultural and landscaping automation solutions. Their product portfolio includes precision farming equipment, autonomous tractor steering systems, and smart turf management tools. The company offers dealer portals, support centers, and comprehensive documentation for developers integrating with their APIs. FJDynamics serves industries such as agriculture, landscaping, and related sectors, focusing on increasing efficiency and sustainability through innovative technology.
image: https://www.fjdynamics.com/web/image/12219-1f6c39ba/%E9%BB%91.png
layout: provider
modified: '2026-12-02'
name: Fjdynamics
nav: Providers
network: true
overview: 'Fjdynamics is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Agriculture, Landscaping, Automation, and Technology.


  Fjdynamics'' developer surface includes support, engineering blog, and 6 more developer resources.'
random_paper: 24
score:
  band: minimal
  composite: 9.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.31
      facet: regulatory
      mean: 15.1
      score: 13.0
      weight: 0.15
    base: 9.62
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.31
  coverage:
    artifact_dirs: 10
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
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 9.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/fjdynamics/fjdynamics-2026-12-08T205744.png
security:
- kind: domain-security
  name: Fjdynamics Domain Security
  slug: fjdynamics-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: fjdynamics
tags:
- Company
- Agriculture
- Landscaping
- Automation
- Technology
website: https://www.fjdynamics.com
---
