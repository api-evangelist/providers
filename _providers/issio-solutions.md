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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/issio-solutions/llms/issio-solutions-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/issio-solutions-llms.txt
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.issio.com/terms-and-conditions/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.issio.com/privacy-policy/
- group: other
  href: https://artifacts.apis.io/issio-solutions/hosts/issio-solutions-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/issio-solutions-hosts.yml
- group: other
  href: https://artifacts.apis.io/issio-solutions/vendors/issio-solutions-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/issio-solutions-vendors.yml
- group: auth
  href: https://artifacts.apis.io/issio-solutions/security/issio-solutions-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/issio-solutions-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.issio.com
coverage:
  checked: '2026-12-23'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found on the provider's hosts.
  evidence:
  - status: no-response
    url: https://api.issio.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-04'
description: Issio Solutions provides a FedRAMP‑authorized SaaS workforce optimization platform for federal agencies and healthcare organizations. The solution combines intelligent scheduling, predictive analytics, and enterprise workforce visibility to help clients anticipate staffing needs, optimize resources, and control labor costs. Features include self‑scheduling, open‑shift management, real‑time command center, and comprehensive labor analytics, all delivered on a secure, Class C (Moderate) DOD IL‑4 compliant infrastructure.
image: https://www.issio.com/wp-content/uploads/2023/12/IssioLogo_color_horz_001.png
layout: provider
modified: '2026-12-04'
name: Issio Solutions
nav: Providers
network: true
overview: Issio Solutions is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Software-as-a-Service, Workforce Optimization, FedRAMP, and Healthcare.
random_paper: 4
score:
  band: minimal
  composite: 8.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 12.1
      score: 8.7
      weight: 0.15
    base: 8.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.43
  coverage:
    artifact_dirs: 9
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 7.5
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 0.9
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/issio-solutions/issio-solutions-2026-12-08T221410.png
security:
- kind: domain-security
  name: Issio Solutions Domain Security
  slug: issio-solutions-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
slug: issio-solutions
tags:
- Company
- Software-as-a-Service
- Workforce Optimization
- FedRAMP
- Healthcare
website: https://www.issio.com
---
