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
- description: HealthEdge provides cloud‑based health‑plan administration platforms; API details are not publicly documented.
  name: HealthEdge API
  slug: healthedge-api
artifact_total: 3
common:
- group: operate
  title: ''
  type: Support
  url: https://healthedge.com/home/support/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.healthedge.com/privacy-policy/
- group: auth
  title: ''
  type: Compliance
  url: https://trust.healthedge.com/
- group: agent
  href: https://artifacts.apis.io/healthedge/llms/healthedge-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/healthedge-llms.txt
- group: agent
  href: https://artifacts.apis.io/healthedge/well-known/healthedge-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/healthedge-well-known.yml
- group: other
  href: https://artifacts.apis.io/healthedge/hosts/healthedge-hosts.yml
  title: ''
  type: Hosts
  url: hosts/healthedge-hosts.yml
- group: other
  href: https://artifacts.apis.io/healthedge/vendors/healthedge-vendors.yml
  title: ''
  type: Vendors
  url: vendors/healthedge-vendors.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://healthedge.com/lines-of-business/plans-with-home-and-host-capabilities/
- group: company
  title: ''
  type: Newsroom
  url: https://healthedge.com/resources/news
- group: other
  title: ''
  type: Leadership
  url: https://healthedge.com/about-us/leadership/
- group: auth
  href: https://artifacts.apis.io/healthedge/security/healthedge-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/healthedge-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/healthedge/security/healthedge-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/healthedge-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://healthedge.com/
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: 403
    url: https://helpcenter.healthedge.com/mcp
  - status: 403
    url: https://trust.healthedge.com/api/mcp
  - status: 200
    url: https://healthedge.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-03'
description: HealthEdge provides cloud‑based health‑plan administration platforms that combine core processing, payment accuracy, risk adjustment, and clinical analytics. Their solutions, such as Enduring Edge (BPaaS) and Integration Edge (EPaaS), help health insurers modernize operations, improve financial outcomes, and embed AI‑driven decision support across workflows. The company serves commercial, government, and dental plans, offering tools for revenue alignment, provider data, and regulatory compliance.
layout: provider
modified: '2026-12-03'
name: HealthEdge
nav: Providers
network: true
overview: 'HealthEdge is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Health Plans, Core Claims Engine, Payment Accuracy, Clinical, and Revenue Align.


  HealthEdge''s developer surface includes support, pricing, and 11 more developer resources.'
random_paper: 35
score:
  band: emerging
  composite: 15.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 12.1
      score: 9.4
      weight: 0.15
    base: 15.51
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.11
  coverage:
    artifact_dirs: 11
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 29.8
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 64.3
    operational_transparency: 0.0
  previous_composite: 15.1
  provenance:
    conformance: first-party
    mcp: derived
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: hitrust
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Health
    regime_id: health
    score: 9.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/healthedge/healthedge-2026-12-08T214043.png
security:
- kind: domain-security
  name: HealthEdge Domain Security
  slug: healthedge-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: HealthEdge Trust Center
  slug: healthedge-trust-center
  summary_line: SOC 2, HIPAA
slug: healthedge
tags:
- Health Plans
- Core Claims Engine
- Payment Accuracy
- Clinical
- Revenue Align
- Provider Atlas
- AI Infrastructure
- Delivery Models
website: https://healthedge.com/
---
