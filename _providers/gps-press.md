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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: signal
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: na
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: na
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: na
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 23.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Georgia Prisoners' Speak Agentic Access
  operation_count: 31
  slug: gps-press-agentic-access
  summary_line: 31 operations
api_count: 1
apis:
- description: Public, read-only data on Georgia's prison system.
  name: Public Data API
  slug: public-data-api
artifact_total: 4
common:
- group: agent
  href: https://artifacts.apis.io/gps-press/agentic-access/gps-press-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/gps-press-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/gps-press/rules/gps-press-rules.yml
  title: ''
  type: Spectral
  url: rules/gps-press-rules.yml
- group: design
  href: https://artifacts.apis.io/gps-press/conformance/gps-press-conformance.yml
  title: ''
  type: Conformance
  url: conformance/gps-press-conformance.yml
- group: agent
  href: https://artifacts.apis.io/gps-press/llms/gps-press-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gps-press-llms.txt
- group: agent
  href: https://artifacts.apis.io/gps-press/well-known/gps-press-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/gps-press-well-known.yml
- group: other
  href: https://artifacts.apis.io/gps-press/hosts/gps-press-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gps-press-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://gps.press/terms/
- group: operate
  title: ''
  type: Support
  url: https://support.gps.press/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://gps.press/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://gps.press/media/
- group: auth
  href: https://artifacts.apis.io/gps-press/security/gps-press-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gps-press-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gps.press/
created: '2026-11-10'
description: GPS is a nonprofit research organization documenting Georgia’s prison system. We track deaths, document conditions and verify our reporting against the State’s own records. The organization provides investigative reporting, data analysis, and advocacy to improve prison accountability and transparency across Georgia.
image: https://gps.press/wp-content/uploads/2026/10/gps-share-card-accountability-2026-10.jpg
layout: provider
modified: '2026-11-10'
name: Georgia Prisoners' Speak
nav: Providers
network: true
overview: 'Georgia Prisoners'' Speak is listed with 1 API on the [APIs.io](https://apis.io/) network: Public Data API. Tagged areas include Non-Profit, Research, Georgia, Prison, and Accountability.


  The Georgia Prisoners'' Speak catalog on APIs.io includes 1 Spectral governance ruleset.


  Georgia Prisoners'' Speak''s developer surface includes support and 11 more developer resources.'
random_paper: 12
rules:
- authorship: generated
  effective_rule_count: 85
  extends:
  - spectral:oas
  name: Georgia Prisoners' Speak API Rules
  rule_count: 44
  severity_counts:
    error: 42
    hint: 0
    info: 1
    warn: 1
  slug: gps-press-rules
score:
  band: emerging
  composite: 21.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    base: 21.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.63
  coverage:
    artifact_dirs: 15
    catalog_earned: 41.5
    catalog_earned_first_party: 0.0
    catalog_gap: 58.5
    catalog_max: 100.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.8
    contract_governance: 18.2
    contract_quality: 12.4
    developer_ergonomics: 4.7
    discoverability: 85.7
    operational_transparency: 0.0
  previous_composite: 21.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/gps-press/gps-press-2026-12-08T213026.png
security:
- kind: domain-security
  name: Georgia Prisoners' Speak Domain Security
  slug: gps-press-domain-security
  summary_line: TLSv1.3 · DMARC
slug: gps-press
tags:
- Non-Profit
- Research
- Georgia
- Prison
- Accountability
website: https://gps.press/
---
