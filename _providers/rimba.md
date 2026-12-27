---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
artifact_total: 3
common:
- group: other
  href: https://artifacts.apis.io/rimba/hosts/rimba-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/rimba-hosts.yml
- group: build
  href: https://artifacts.apis.io/rimba/integrations/rimba-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/rimba-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/rimba/vendors/rimba-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/rimba-vendors.yml
- group: auth
  href: https://artifacts.apis.io/rimba/security/rimba-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/rimba-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/rimba/security/rimba-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/rimba-domain-security.yml
- group: start
  title: ''
  type: Login
  url: https://app.rimba.ai/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.rimba.ai/term-of-service
- group: company
  title: ''
  type: Blog
  url: https://www.rimba.ai/news-resources
- group: operate
  title: ''
  type: Support
  url: https://www.rimba.ai/contact-us
- group: company
  title: ''
  type: Website
  url: https://www.rimba.ai/
coverage:
  checked: '2026-12-23'
  detail: 'rimba.ai is a demo-led SaaS for renewable fuel compliance: its full sitemap lists product, industry, partner and news pages but no developer docs, API reference or contract, partner integrations are scoped per customer ("Discuss your integration"), and api.rimba.ai, rimba.ai and app.rimba.ai served no OpenAPI, GraphQL, MCP or agent card at discovery paths.'
  evidence:
  - status: 200
    url: https://www.rimba.ai/
  - status: 200
    url: https://www.rimba.ai/sitemap.xml
  - status: 200
    url: https://www.rimba.ai/partners/aveva
  - status: 200
    url: https://app.rimba.ai/
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Rimba is a Y Combinator-backed industrial intelligence company building AI-native compliance software and services for energy and renewable fuel teams. Its platform covers low carbon fuel programs (LCFS, RFS, ISCC, 45Z, CORSIA, CFR), chain-of-custody and mass-balance reconciliation, carbon intensity and GHG accounting from plant meter and historian data, and maintenance intelligence. Rimba publishes no public developer API; integrations with historians, ERPs and cloud data platforms are scoped with customers.
image: https://www.rimba.ai/social-image
layout: provider
modified: '2026-12-23'
name: Rimba
nav: Providers
network: true
overview: 'Rimba is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Compliance, Renewable Fuels, Energy, and Carbon Accounting.


  Rimba''s developer surface includes engineering blog, support, and 8 more developer resources.'
plans:
- name: Rimba Plans Pricing
  plan_count: 0
  slug: rimba-plans-pricing
random_paper: 3
score:
  band: minimal
  composite: 10.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 13.2
      score: 8.9
      weight: 0.15
    base: 11.32
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.68
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 8.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Rimba Domain Security
  slug: rimba-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Rimba Trust Center
  slug: rimba-trust-center
  summary_line: trust center published
slug: rimba
tags:
- Company
- Compliance
- Renewable Fuels
- Energy
- Carbon Accounting
- Industrial AI
- Sustainability
website: https://www.rimba.ai/
---
