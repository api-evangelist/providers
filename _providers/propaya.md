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
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/propaya/hosts/propaya-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/propaya-hosts.yml
- group: other
  href: https://artifacts.apis.io/propaya/vendors/propaya-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/propaya-vendors.yml
- group: auth
  href: https://artifacts.apis.io/propaya/security/propaya-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/propaya-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.propaya.com
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.propaya.com/terms-of-service
- group: start
  title: ''
  type: SignUp
  url: https://enterprise.propaya.com/
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/propaya/
coverage:
  checked: '2026-12-23'
  detail: Propaya's own site (homepage, features, contact, terms) sells a web app at enterprise.propaya.com with demo-quoted pricing and documents no API, docs host, SDK, llms.txt or MCP server; the undocumented backend host api.propaya.com answers 401 to every path including its root.
  evidence:
  - status: 200
    url: https://www.propaya.com/features
  - status: 404
    url: https://www.propaya.com/llms.txt
  - status: 401
    url: https://api.propaya.com/
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Propaya offers an AI‑driven platform that abstracts commercial lease documents and adds property health signals such as mold, moisture, pests, allergens, and indoor air quality. The service provides structured insights on lease terms, obligations, costs, and environmental risks, and is used by investors, brokers, property managers, and data centers for lease review and risk assessment.
layout: provider
modified: '2026-12-23'
name: Propaya
nav: Providers
network: true
overview: 'Propaya is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Lease Review, Property Intelligence, Real Estate, Artificial Intelligence, and Building Health.


  Propaya''s developer surface includes signup flow and 6 more developer resources.'
plans:
- name: Propaya Plans Pricing
  plan_count: 0
  slug: propaya-plans-pricing
random_paper: 4
score:
  band: minimal
  composite: 7.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.14
      facet: regulatory
      mean: 12.1
      score: 4.5
      weight: 0.15
    base: 8.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.14
  coverage:
    artifact_dirs: 7
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 19.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 44.6
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 4.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Propaya Domain Security
  slug: propaya-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: propaya
tags:
- Lease Review
- Property Intelligence
- Real Estate
- Artificial Intelligence
- Building Health
website: https://www.propaya.com
---
