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
api_count: 0
artifact_total: 1
common:
- group: design
  href: https://artifacts.apis.io/eyeque/conformance/eyeque-conformance.yml
  title: ''
  type: Conformance
  url: conformance/eyeque-conformance.yml
- group: other
  href: https://artifacts.apis.io/eyeque/hosts/eyeque-hosts.yml
  title: ''
  type: Hosts
  url: hosts/eyeque-hosts.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/EyeQue
- group: auth
  href: https://artifacts.apis.io/eyeque/security/eyeque-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/eyeque-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.eyeque.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.eyeque.com/about-us/
- group: company
  title: ''
  type: Blog
  url: https://www.eyeque.com/blog/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.eyeque.com/terms_of_service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.eyeque.com/privacy_policy/
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: 200
    url: https://www.eyeque.com/
  - status: 200
    url: https://www.nasdaqprivatemarket.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-01'
description: EyeQue provides clinically‑grade, smartphone‑powered vision testing tools that enable consumers to measure visual acuity, pupillary distance, and other eye health metrics at home. Their product suite includes VERAI, Insight Lite, PDCheck, PDCheck AR, MyReaderNumber, and a professional portal, all backed by FDA registration and AI‑driven analysis. EyeQue serves both individual users and eye‑care professionals, offering subscription‑based vision tracking, prescription renewal, and integration with optical retailers.
image: https://www.eyeque.com/wp-content/uploads/2026/08/EyeQue_Facebook_OG_1200x630.jpg
layout: provider
modified: '2026-12-01'
name: EyeQue
nav: Providers
network: true
overview: 'EyeQue is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Vision, Health Tech, Mobile App, Consumer, and Eye Care.


  EyeQue''s developer surface includes documentation, engineering blog, and 7 more developer resources.'
random_paper: 14
score:
  band: emerging
  composite: 13.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.22
      facet: regulatory
      mean: 12.1
      score: 10.6
      weight: 0.15
    base: 13.35
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.12
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 48.2
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.1
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    - jurisdiction: US
      standard: ccpa
    - jurisdiction: US
      standard: hipaa
    jurisdictions_satisfied: 2
    matched_via: tags
    regime: Health
    regime_id: health
    score: 10.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: EyeQue Domain Security
  slug: eyeque-domain-security
  summary_line: TLSv1.3 · DMARC
slug: eyeque
tags:
- Vision
- Health Tech
- Mobile App
- Consumer
- Eye Care
website: https://www.eyeque.com/
---
