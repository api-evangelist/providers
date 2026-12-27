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
  score: 6.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/redwood-software/llms/redwood-software-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/redwood-software-llms.txt
- group: agent
  href: https://artifacts.apis.io/redwood-software/well-known/redwood-software-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/redwood-software-well-known.yml
- group: other
  href: https://artifacts.apis.io/redwood-software/hosts/redwood-software-hosts.yml
  title: ''
  type: Hosts
  url: hosts/redwood-software-hosts.yml
- group: other
  href: https://artifacts.apis.io/redwood-software/vendors/redwood-software-vendors.yml
  title: ''
  type: Vendors
  url: vendors/redwood-software-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.redwood.com/trust/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.redwood.com/legal/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.redwood.com/legal/privacy-policy/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.redwood.com/pricing/
- group: company
  title: ''
  type: Newsroom
  url: https://www.redwood.com/newsroom/
- group: company
  title: ''
  type: Blog
  url: https://www.redwood.com/blog/
- group: auth
  href: https://artifacts.apis.io/redwood-software/security/redwood-software-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/redwood-software-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://redwood.com
coverage:
  checked: '2026-12-14'
  detail: Redwood Software provides no public developer program or API documentation.
  evidence:
  - status: 200
    url: https://redwood.com
  reason: no-developer-program
  state: none
created: '2026-12-14'
description: Redwood Software provides an autonomous enterprise AI orchestration platform that automates complex business processes across finance, workload automation, and SAP integrations. Their solutions include RunMyJobs cloud, Finance Automation, and a suite of SAP connectors, enabling enterprises to streamline operations, improve efficiency, and achieve digital transformation.
image: https://www.redwood.com/wp-content/uploads/opengraph.jpg
layout: provider
modified: '2026-12-14'
name: Redwood Software
nav: Providers
network: true
overview: 'Redwood Software is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Automation, Artificial Intelligence, Enterprise, and SAP.


  Redwood Software''s developer surface includes pricing, engineering blog, and 10 more developer resources.'
random_paper: 36
score:
  band: emerging
  composite: 13.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.78
      facet: regulatory
      mean: 15.1
      score: 20.3
      weight: 0.15
    base: 12.55
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.33
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 31.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Redwood Software Domain Security
  slug: redwood-software-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: redwood-software
tags:
- Company
- Automation
- Artificial Intelligence
- Enterprise
- SAP
website: https://redwood.com
---
