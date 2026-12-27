---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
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
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: verified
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
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 19.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Customer education platform API providing access to content authoring, analytics, and integration endpoints.
  name: Parta API
  slug: parta-api
artifact_total: 5
asyncapis:
- description: ''
  name: Parta Io Webhooks
  slug: parta-io-webhooks
common:
- group: commercial
  href: https://artifacts.apis.io/parta-io/plans/parta-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/parta-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/parta-io/asyncapi/parta-io-webhooks.yml
  title: ''
  type: Webhooks
  url: asyncapi/parta-io-webhooks.yml
- group: auth
  title: ''
  type: Compliance
  url: https://parta.io/trust-center/
- group: agent
  href: https://artifacts.apis.io/parta-io/llms/parta-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/parta-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/parta-io/well-known/parta-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/parta-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/parta-io/hosts/parta-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/parta-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/parta-io/vendors/parta-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/parta-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/parta-io/security/parta-io-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/parta-io-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/parta-io/security/parta-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/parta-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://parta.io/
- group: company
  title: ''
  type: Blog
  url: https://parta.io/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://parta.io/pricing/
- group: operate
  title: ''
  type: HelpCenter
  url: https://help.parta.io/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://parta.s3.us-east-1.amazonaws.com/Parta.io+Privacy+Policy.pdf
coverage:
  checked: '2026-12-24'
  detail: Documentation is publicly available but no OpenAPI, GraphQL, AsyncAPI, gRPC, or WSDL spec could be retrieved.
  evidence:
  - status: 410
    url: https://api.parta.io/openapi.json
  - status: 410
    url: https://api.parta.io/openapi.yaml
  - status: 410
    url: https://api.parta.io/v1/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-24'
description: Parta Block Builder provides a customer education platform that enables organizations to create, distribute, and measure learning content across the entire customer lifecycle. Powered by AI, the service helps drive results by turning education into a systematic, data‑driven experience. The platform supports content authoring, analytics, and integration with existing CX tools, aiming to improve onboarding, product adoption, and ongoing customer success.
image: https://parta.io/wp-content/uploads/2026/06/381305834.png
layout: provider
modified: '2026-12-24'
name: Parta Block Builder
nav: Providers
network: true
overview: 'Parta Block Builder is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Education, Platform, Artificial Intelligence, Customer Success, and Learning.


  The Parta Block Builder catalog on APIs.io includes 1 event-driven AsyncAPI specification.


  Parta Block Builder''s developer surface includes engineering blog, pricing, and 12 more developer resources.'
plans:
- name: Parta Block Builder Plans Pricing
  plan_count: 9
  slug: parta-io-plans-pricing
random_paper: 37
score:
  band: thin
  composite: 28.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.12
      facet: regulatory
      mean: 18.4
      score: 10.9
      weight: 0.15
    base: 29.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 28.44
  coverage:
    artifact_dirs: 10
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 55.3
    contract_governance: 0.0
    contract_quality: 39.0
    developer_ergonomics: 7.0
    discoverability: 64.3
    operational_transparency: 7.1
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 10.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Parta Block Builder Domain Security
  slug: parta-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Parta Block Builder Trust Center
  slug: parta-io-trust-center
  summary_line: SOC 2, ISO 27001, GDPR
slug: parta-io
tags:
- Education
- Platform
- Artificial Intelligence
- Customer Success
- Learning
website: https://parta.io/
---
