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
api_count: 1
apis:
- description: Portpro provides a modern drayage transportation management system with an API referenced on their site, but no machine‑readable contract was found.
  name: Portpro API
  slug: portpro-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/portpro/vendors/portpro-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/portpro-vendors.yml
- group: operate
  href: https://artifacts.apis.io/portpro/changelog/portpro-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/portpro-changelog.yml
- group: design
  href: https://artifacts.apis.io/portpro/conformance/portpro-conformance.yml
  title: ''
  type: Conformance
  url: conformance/portpro-conformance.yml
- group: other
  href: https://artifacts.apis.io/portpro/hosts/portpro-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/portpro-hosts.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://portpro.io/release-notes
- group: start
  title: ''
  type: GettingStarted
  url: https://portpro.io/all-resources/blog/article/navigating-the-waters-a-deep-dive-into-portpro-s-onboarding-process
- group: docs
  title: ''
  type: Documentation
  url: https://developer.portpro.io/
- group: auth
  href: https://artifacts.apis.io/portpro/security/portpro-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/portpro-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://portpro.io
- group: operate
  title: ''
  type: Support
  url: https://portpro.io/contact-sales
- group: company
  title: ''
  type: Blog
  url: https://portpro.io/all-resources/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://portpro.io/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://portpro.io/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://portpro.io/roi-calculator
coverage:
  checked: '2026-12-19'
  detail: Website provides HTML docs but no OpenAPI/Swagger spec was discoverable.
  evidence:
  - status: 404
    url: https://portpro.io/openapi.json
  - status: 404
    url: https://portpro.io/swagger.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-19'
description: Portpro provides a modern drayage transportation management system (TMS) that automates and optimizes freight movement between ports and warehouses. Their platform combines AI-driven workflow automation, real‑time visibility, and integrated billing to reduce manual effort for carriers, brokers, and shippers. Portpro’s solution includes features such as automated load matching, AI‑assisted pricing, compliance management, and a partner ecosystem for extended logistics services. The company emphasizes ease of use, scalability, and data‑driven decision making to help logistics firms improve efficiency and profitability.
layout: provider
modified: '2026-12-19'
name: Portpro
nav: Providers
network: true
overview: 'Portpro is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Logistics, Transportation, TMS, Artificial Intelligence, and Freight.


  Portpro''s developer surface includes changelog, getting-started guide, documentation, support, engineering blog, pricing, and 8 more developer resources.'
random_paper: 30
score:
  band: emerging
  composite: 20.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    base: 20.08
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.96
  coverage:
    artifact_dirs: 9
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 27.9
    discoverability: 53.6
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 20.0
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Portpro Domain Security
  slug: portpro-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: portpro
tags:
- Logistics
- Transportation
- TMS
- Artificial Intelligence
- Freight
website: https://portpro.io
---
