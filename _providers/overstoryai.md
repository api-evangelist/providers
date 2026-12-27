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
- description: Overstory provides AI‑powered grid risk management APIs (no public contract discovered).
  name: Overstory API
  slug: overstory-api
artifact_total: 3
common:
- group: auth
  href: https://artifacts.apis.io/overstoryai/well-known/overstoryai-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/overstoryai-security.txt
- group: auth
  href: https://artifacts.apis.io/overstoryai/well-known/overstoryai-help-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/overstoryai-help-security.txt
- group: agent
  href: https://artifacts.apis.io/overstoryai/well-known/overstoryai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/overstoryai-well-known.yml
- group: other
  href: https://artifacts.apis.io/overstoryai/hosts/overstoryai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/overstoryai-hosts.yml
- group: other
  href: https://artifacts.apis.io/overstoryai/vendors/overstoryai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/overstoryai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.overstory.com/terms-of-use
- group: operate
  title: ''
  type: Support
  url: https://help.overstory.com/en/
- group: auth
  title: ''
  type: Security
  url: https://www.overstory.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.overstory.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.overstory.com/media
- group: company
  title: ''
  type: Blog
  url: https://www.overstory.com/blog/series-b-announcement
- group: docs
  title: ''
  type: Documentation
  url: https://help.overstory.com/
- group: auth
  href: https://artifacts.apis.io/overstoryai/security/overstoryai-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/overstoryai-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/overstoryai/security/overstoryai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/overstoryai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.overstory.com
coverage:
  checked: '2026-12-18'
  detail: Help center pages require JavaScript rendering and return no machine‑readable API spec.
  evidence:
  - status: 302
    url: https://help.overstory.com/en/
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-18'
description: Overstory provides AI‑powered grid risk management for utilities, combining satellite imagery, computer‑vision, and weather data to identify vegetation and wildfire hazards. The platform helps utilities reduce outages, plan maintenance, and comply with safety regulations. Overstory serves six of the ten largest North American utilities and operates globally, with teams in the US, Europe, and Canada. It offers a unified view of risk, integrating data from sensors, cameras, and work‑order systems to enable proactive decision‑making and cost savings.
image: https://cdn.prod.website-files.com/6a96c95f83da640daa025264/6ae1ec6ea1c644c8cc1fd5f8_Open%20Graph%20Option%201%201%20(1).png
layout: provider
modified: '2026-12-18'
name: Overstory
nav: Providers
network: true
overview: 'Overstory is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Grid Risk Management, Utilities, Vegetation Management, and AI‑powered Analytics.


  Overstory''s developer surface includes support, engineering blog, documentation, and 12 more developer resources.'
random_paper: 23
score:
  band: emerging
  composite: 14.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.78
      facet: regulatory
      mean: 13.2
      score: 18.4
      weight: 0.15
    base: 13.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.75
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 60.7
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Overstory Domain Security
  slug: overstoryai-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Overstory Vulnerability Disclosure
  slug: overstoryai-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: overstoryai
tags:
- Grid Risk Management
- Utilities
- Vegetation Management
- AI‑powered Analytics
website: https://www.overstory.com
---
