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
- description: VinSolutions provides a cloud‑based CRM and dealership management platform. The public website does not expose a machine‑readable API specification.
  name: VinSolutions API
  slug: vinsolutions-api
artifact_total: 3
common:
- group: auth
  title: ''
  type: Security
  url: https://www.coxautoinc.com/responsible-disclosure
- group: auth
  href: https://artifacts.apis.io/vinsolutions/well-known/vinsolutions-vinsolutions-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/vinsolutions-vinsolutions-security.txt
- group: auth
  href: https://artifacts.apis.io/vinsolutions/well-known/vinsolutions-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/vinsolutions-security.txt
- group: agent
  href: https://artifacts.apis.io/vinsolutions/well-known/vinsolutions-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/vinsolutions-well-known.yml
- group: other
  href: https://artifacts.apis.io/vinsolutions/hosts/vinsolutions-hosts.yml
  title: ''
  type: Hosts
  url: hosts/vinsolutions-hosts.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.vinsolutions.com/privacy-terms/privacy/
- group: operate
  title: ''
  type: ChangeLog
  url: https://www.vinsolutions.com/whats-new/
- group: company
  title: ''
  type: Blog
  url: https://www.vinsolutions.com/resources/resource-format/blog/
- group: auth
  href: https://artifacts.apis.io/vinsolutions/security/vinsolutions-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/vinsolutions-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/vinsolutions/security/vinsolutions-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/vinsolutions-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://vinsolutions.com/
coverage:
  checked: '2026-11-16'
  detail: The provider’s website offers no public OpenAPI, AsyncAPI, GraphQL, or other machine‑readable API specification.
  evidence:
  - status: 596
    url: https://api.vinsolutions.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-16'
description: VinSolutions, a subsidiary of Cox Automotive, provides a cloud‑based CRM and dealership management platform that helps auto dealers streamline sales, marketing, and customer relationships. The solution includes tools for CRM, desking, AI‑driven insights, automotive marketing, and integrations with industry partners, aiming to improve dealer efficiency and profitability across the United States.
image: https://www.vinsolutions.com/wp-content/uploads/sites/2/2025/10/CRS25_0113_NADA_2026_Website-Header_Brand_VIN_596x420_v1_a4eb61.png
layout: provider
modified: '2026-11-16'
name: VinSolutions
nav: Providers
network: true
overview: 'VinSolutions is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Automotive, CRM, Dealership, Software, and Cox Automotive.


  VinSolutions'' developer surface includes changelog, engineering blog, and 9 more developer resources.'
random_paper: 21
score:
  band: emerging
  composite: 12.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.45
      facet: regulatory
      mean: 15.1
      score: 18.1
      weight: 0.15
    base: 12.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.49
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 67.9
    operational_transparency: 23.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.5
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: VinSolutions Domain Security
  slug: vinsolutions-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: VinSolutions Vulnerability Disclosure
  slug: vinsolutions-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: vinsolutions
tags:
- Automotive
- CRM
- Dealership
- Software
- Cox Automotive
website: https://vinsolutions.com/
---
