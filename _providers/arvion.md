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
  href: https://artifacts.apis.io/arvion/hosts/arvion-hosts.yml
  title: ''
  type: Hosts
  url: hosts/arvion-hosts.yml
- group: company
  title: ''
  type: Website
  url: https://arvion.com
- group: auth
  href: https://artifacts.apis.io/arvion/security/arvion-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/arvion-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/arvion-palmpay
- group: company
  title: ''
  type: Facebook
  url: https://www.facebook.com/arvion.tech/
coverage:
  checked: '2026-12-09'
  detail: arvion.com says PalmPay integrates "via SDK" and by API, but every route to it is a "Get offer"/"Book a demo" request form; no developer docs, SDK download or spec is public, and the inferred api./docs./developers.arvion.com hosts all answer nginx 403.
  evidence:
  - status: 200
    url: https://arvion.com/
  - status: 403
    url: https://api.arvion.com/
  - status: 403
    url: https://docs.arvion.com/
  - status: 403
    url: https://developers.arvion.com/
  reason: sales-gate
  state: gated
created: '2026-12-09'
description: ARVION (Arvion Tech FZ-LLC, Dubai, UAE) builds palm vein biometric authentication infrastructure. Its PalmPay ecosystem combines near-infrared palm scanning terminals and sensors, a biometric matching server, payment engine and encryption for contactless payments, identity verification and access control in banking and ATMs, retail POS, public transport ticketing, healthcare, hospitality and government services, with on-premises storage of encrypted biometric templates. The company states that integration is delivered through APIs and an SDK customised per client, but publishes no public API documentation, specification or developer portal; access is arranged through a sales demo and partnership request.
image: https://static.tildacdn.net/tild6261-3934-4634-b439-383666393163/_.svg
layout: provider
modified: '2026-12-09'
name: ARVION
nav: Providers
network: true
overview: ARVION is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Biometrics, Authentication, Identity Verification, and Payments.
plans:
- name: ARVION Plans Pricing
  plan_count: 0
  slug: arvion-plans-pricing
random_paper: 15
score:
  band: minimal
  composite: 2.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.78
      facet: regulatory
      mean: 19.5
      score: 1.0
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 2.05
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 2.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 1.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: ARVION Domain Security
  slug: arvion-domain-security
  summary_line: TLSv1.3
slug: arvion
tags:
- Company
- Biometrics
- Authentication
- Identity Verification
- Payments
- Point-of-Sale
- Access Control
- Palm Vein
website: https://arvion.com
---
