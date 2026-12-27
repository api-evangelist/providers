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
- group: commercial
  href: https://artifacts.apis.io/onsurity/plans/onsurity-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/onsurity-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/onsurity/conformance/onsurity-conformance.yml
  title: ''
  type: Conformance
  url: conformance/onsurity-conformance.yml
- group: agent
  href: https://artifacts.apis.io/onsurity/llms/onsurity-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/onsurity-llms.txt
- group: other
  href: https://artifacts.apis.io/onsurity/hosts/onsurity-hosts.yml
  title: ''
  type: Hosts
  url: hosts/onsurity-hosts.yml
- group: other
  href: https://artifacts.apis.io/onsurity/vendors/onsurity-vendors.yml
  title: ''
  type: Vendors
  url: vendors/onsurity-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://www.onsurity.com/trust
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.onsurity.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.onsurity.com/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.onsurity.com/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://www.onsurity.com/newsroom
- group: docs
  title: ''
  type: Documentation
  url: https://www.onsurity.com/guides
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.onsurity.com/changelog
- group: company
  title: ''
  type: Blog
  url: https://www.onsurity.com/blog
- group: auth
  href: https://artifacts.apis.io/onsurity/security/onsurity-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/onsurity-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.onsurity.com
coverage:
  checked: '2026-12-17'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found on any discovered host.
  evidence:
  - status: 404
    url: https://api.onsurity.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-17'
description: Onsurity Technologies Private Limited provides a monthly employee healthcare platform for Indian businesses, bundling health membership, wellness benefits, and financial protection into a single subscription. Teams can offer hospitalisation cover, personal accident, term life, teleconsultations, health check‑ups and more, with claims managed via a dashboard. The service is IRDAI‑registered through Atmanirbhar Suraksha Insurance Private Limited and is not an insurer itself.
image: https://www.onsurity.com/opengraph-image?4e544e4366c8f60b
layout: provider
modified: '2026-12-17'
name: Onsurity
nav: Providers
network: true
overview: 'Onsurity is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Employee Insurance, Corporate Wellness, Health Membership, Business Insurance, and HR Platform.


  Onsurity''s developer surface includes pricing, documentation, changelog, engineering blog, and 11 more developer resources.'
plans:
- name: Onsurity Plans Pricing
  plan_count: 3
  slug: onsurity-plans-pricing
random_paper: 29
score:
  band: emerging
  composite: 21.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.51
      facet: regulatory
      mean: 16.6
      score: 20.0
      weight: 0.15
    base: 21.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.88
  coverage:
    artifact_dirs: 10
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 57.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 57.1
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 21.9
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 20.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Onsurity Domain Security
  slug: onsurity-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: onsurity
tags:
- Employee Insurance
- Corporate Wellness
- Health Membership
- Business Insurance
- HR Platform
- Insurtech
website: https://www.onsurity.com
---
