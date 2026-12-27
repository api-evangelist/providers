---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
api_count: 1
apis:
- description: Provides real‑time monitoring and alerting for service outages via the Status Is Down platform. Documentation is available at the business MCP page, but no machine‑readable contract was found.
  name: Status Is Down API
  slug: status-is-down-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/statusisdown-com/plans/statusisdown-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/statusisdown-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/statusisdown-com/llms/statusisdown-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/statusisdown-com-llms.txt
- group: other
  href: https://artifacts.apis.io/statusisdown-com/hosts/statusisdown-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/statusisdown-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/statusisdown-com/vendors/statusisdown-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/statusisdown-com-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://statusisdown.com/login
- group: auth
  href: https://artifacts.apis.io/statusisdown-com/security/statusisdown-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/statusisdown-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://statusisdown.com/
- group: docs
  title: ''
  type: Documentation
  url: https://statusisdown.com/business/mcp
- group: commercial
  title: ''
  type: Pricing
  url: https://statusisdown.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://statusisdown.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://statusisdown.com/privacy
coverage:
  checked: '2026-11-25'
  detail: Documentation page exists but no OpenAPI/AsyncAPI/GraphQL spec was found despite probing.
  evidence:
  - status: 200
    url: https://statusisdown.com/business/mcp
  - status: 404
    url: https://api.statusisdown.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-25'
description: Status Is Down provides real‑time monitoring of outages and downtime for popular online services. Users can set up free alerts, track the status of over 14,000 services, and view detailed recovery analysis. The platform offers white‑label status pages for websites, enterprise solutions, and a mobile app for on‑the‑go monitoring. It serves both consumers and businesses looking to improve reliability and communicate incidents effectively.
image: https://statusdown-ctjsvdng.manus.space/manus-storage/homepage-social-hero-1200x630_b30bb081.png
layout: provider
modified: '2026-11-25'
name: Status Is Down
nav: Providers
network: true
overview: 'Status Is Down is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Monitoring, Outages, Status Pages, and Alerts.


  Status Is Down''s developer surface includes documentation, pricing, and 9 more developer resources.'
plans:
- name: Status Is Down Plans Pricing
  plan_count: 2
  slug: statusisdown-com-plans-pricing
random_paper: 20
score:
  band: emerging
  composite: 18.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 18.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.11
  coverage:
    artifact_dirs: 9
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 53.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.1
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Status Is Down Domain Security
  slug: statusisdown-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: statusisdown-com
tags:
- Company
- Monitoring
- Outages
- Status Pages
- Alerts
website: https://statusisdown.com/
---
