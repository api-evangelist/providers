---
access_model:
  confidence: low
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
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
- group: auth
  href: https://artifacts.apis.io/careplankit-com/security/careplankit-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/careplankit-com-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/careplankit-com/llms/careplankit-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/careplankit-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/careplankit-com/well-known/careplankit-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/careplankit-com-security.txt
- group: agent
  href: https://artifacts.apis.io/careplankit-com/well-known/careplankit-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/careplankit-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/careplankit-com/hosts/careplankit-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/careplankit-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/careplankit-com/vendors/careplankit-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/careplankit-com-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://careplankit.com/privacy/
- group: auth
  href: https://artifacts.apis.io/careplankit-com/security/careplankit-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/careplankit-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/careplankit-com/security/careplankit-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/careplankit-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://careplankit.com/
- group: other
  href: https://artifacts.apis.io/careplankit-com/privacy/careplankit-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/careplankit-com-privacy-policy.yml
coverage:
  checked: '2026-11-03'
  detail: The provider's website offers no developer documentation or public API information.
  evidence:
  - status: 200
    url: https://careplankit.com/
  reason: no-developer-program
  state: none
created: '2026-11-03'
description: CarePlanKit provides free nursing care plan examples for 91 conditions and a builder that assembles a structured study draft (diagnosis, goals, interventions, rationale) for students. It offers unlimited plans with no account or payment, targeting nursing students and educators.
image: https://careplankit.com/og.png
layout: provider
modified: '2026-11-03'
name: CarePlanKit
nav: Providers
network: true
overview: CarePlanKit is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Nursing, Education, Care Plans, Free, and Builder.
random_paper: 10
score:
  band: minimal
  composite: 10.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.21
      facet: regulatory
      mean: 18.4
      score: 17.0
      weight: 0.15
    base: 10.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.2
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 66.1
    operational_transparency: 9.5
  previous_composite: 10.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 17.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: CarePlanKit Domain Security
  slug: careplankit-com-domain-security
  summary_line: TLSv1.3 · HSTS
- kind: vulnerability-disclosure
  name: CarePlanKit Vulnerability Disclosure
  slug: careplankit-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: careplankit-com
tags:
- Nursing
- Education
- Care Plans
- Free
- Builder
website: https://careplankit.com/
---
