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
- description: AutoFlight provides aerial transport services via its drone platform.
  name: Autoflight API
  slug: autoflight-api
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/autoflight/well-known/autoflight-clarity-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/autoflight-clarity-security.txt
- group: agent
  href: https://artifacts.apis.io/autoflight/well-known/autoflight-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/autoflight-well-known.yml
- group: auth
  title: ''
  type: Security
  url: https://clarity.com/vdp
- group: other
  href: https://artifacts.apis.io/autoflight/hosts/autoflight-hosts.yml
  title: ''
  type: Hosts
  url: hosts/autoflight-hosts.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.autoflight.com/en/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://www.autoflight.com/en/news/
- group: auth
  href: https://artifacts.apis.io/autoflight/security/autoflight-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/autoflight-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/autoflight/security/autoflight-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/autoflight-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.autoflight.com/en/
- group: other
  href: https://artifacts.apis.io/autoflight/privacy/autoflight-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/autoflight-privacy-policy.yml
coverage:
  checked: '2026-09-26'
  detail: The Autoflight website renders content via JavaScript, preventing automated extraction of API specifications.
  evidence:
  - status: 200
    url: https://www.autoflight.com/en/
  reason: js-rendered-docs
  state: unreadable
created: '2026-09-26'
description: Autoflight builds the future of mass individual aerial transport, offering high‑reliability, all‑weather capable drone solutions for personal and commercial flight. The company focuses on innovative aviation technology, safety, and sustainability, aiming to democratize air mobility for everyday users and businesses alike.
layout: provider
modified: '2026-09-26'
name: Autoflight
nav: Providers
network: true
overview: Autoflight is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include eVTOL, Air Taxi, Advanced Air Mobility, Aviation, and Transportation.
random_paper: 39
score:
  band: minimal
  composite: 10.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.12
      facet: regulatory
      mean: 15.1
      score: 15.9
      weight: 0.15
    base: 10.41
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.53
  coverage:
    artifact_dirs: 8
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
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
  previous_composite: 10.5
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/autoflight/autoflight-2026-10-11T100921.png
security:
- kind: domain-security
  name: Autoflight Domain Security
  slug: autoflight-domain-security
  summary_line: TLSv1.2
- kind: vulnerability-disclosure
  name: Autoflight Vulnerability Disclosure
  slug: autoflight-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: autoflight
tags:
- eVTOL
- Air Taxi
- Advanced Air Mobility
- Aviation
- Transportation
- Certification
website: https://www.autoflight.com/en/
---
