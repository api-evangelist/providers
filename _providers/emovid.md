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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
  score: 14.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Emovid provides a verified asynchronous video messaging platform via its API.
  name: Emovid API
  slug: emovid-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/emovid/plans/emovid-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/emovid-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/emovid/well-known/emovid-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/emovid-well-known.yml
- group: other
  href: https://artifacts.apis.io/emovid/hosts/emovid-hosts.yml
  title: ''
  type: Hosts
  url: hosts/emovid-hosts.yml
- group: other
  href: https://artifacts.apis.io/emovid/vendors/emovid-vendors.yml
  title: ''
  type: Vendors
  url: vendors/emovid-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.emovid.com/
- group: auth
  href: https://artifacts.apis.io/emovid/security/emovid-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/emovid-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.emovid.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://app.emovid.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.emovid.com/pricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.emovid.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.emovid.com/privacy/
- group: auth
  href: https://artifacts.apis.io/emovid/security/emovid-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/emovid-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.emovid.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://app.emovid.com/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.emovid.com/pricing/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.emovid.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.emovid.com/privacy/
coverage:
  checked: '2026-12-01'
  detail: Developer portal returns HTML pages but no OpenAPI, AsyncAPI, GraphQL, gRPC or WSDL contracts were found.
  evidence:
  - status: 401
    url: https://api.emovid.com/openapi.json
  - status: 401
    url: https://api.emovid.com/swagger.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-01'
description: Emovid provides a verified asynchronous video messaging platform that enables businesses to create, send, and manage secure video communications. The service includes patented technology for deep‑fake detection, end‑to‑end encryption, and compliance‑ready audit trails, targeting enterprise, education, healthcare, and nonprofit sectors. Emovid’s platform supports integrations with popular apps and offers customizable workflows for sales, HR, and remote teams.
image: https://www.emovid.com/wp-content/uploads/2026/03/Main-Pages.jpg
layout: provider
modified: '2026-12-01'
name: Emovid
nav: Providers
network: true
overview: 'Emovid is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Video Messaging, Asynchronous Communication, Enterprise, Security, and Integration.


  Emovid''s developer surface includes pricing and 16 more developer resources.'
plans:
- name: Emovid Plans Pricing
  plan_count: 2
  slug: emovid-plans-pricing
random_paper: 4
score:
  band: emerging
  composite: 12.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.08
      facet: regulatory
      mean: 15.1
      score: 14.6
      weight: 0.15
    base: 12.25
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.18
  coverage:
    artifact_dirs: 8
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.2
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Emovid Domain Security
  slug: emovid-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: emovid
tags:
- Video Messaging
- Asynchronous Communication
- Enterprise
- Security
- Integration
website: https://www.emovid.com/
---
