---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - rate-limits
  - security
  trial: false
  try_now: false
agent_readiness:
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: derived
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.2
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: Gurbani Soul (Hukamnama API) Agentic Access
  operation_count: 1
  slug: gurbanisoul-com-agentic-access
  summary_line: 1 operation
api_count: 1
apis:
- description: Public API delivering the daily Hukamnama from Sri Harmandir Sahib in Amritsar.
  name: Hukamnama API
  slug: hukamnama-api
artifact_total: 5
common:
- group: agent
  href: https://artifacts.apis.io/gurbanisoul-com/agentic-access/gurbanisoul-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/gurbanisoul-com-agentic-access.yml
- group: operate
  href: https://artifacts.apis.io/gurbanisoul-com/rate-limits/gurbanisoul-com-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/gurbanisoul-com-rate-limits.yml
- group: design
  href: https://artifacts.apis.io/gurbanisoul-com/rules/gurbanisoul-com-rules.yml
  title: ''
  type: Spectral
  url: rules/gurbanisoul-com-rules.yml
- group: design
  href: https://artifacts.apis.io/gurbanisoul-com/vocabulary/gurbanisoul-com-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/gurbanisoul-com-vocabulary.yml
- group: operate
  href: https://artifacts.apis.io/gurbanisoul-com/changelog/gurbanisoul-com-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/gurbanisoul-com-changelog.yml
- group: design
  href: https://artifacts.apis.io/gurbanisoul-com/conventions/gurbanisoul-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/gurbanisoul-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/gurbanisoul-com/conformance/gurbanisoul-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/gurbanisoul-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/gurbanisoul-com/llms/gurbanisoul-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/gurbanisoul-com-llms.txt
- group: other
  href: https://artifacts.apis.io/gurbanisoul-com/hosts/gurbanisoul-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/gurbanisoul-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/gurbanisoul-com/vendors/gurbanisoul-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/gurbanisoul-com-vendors.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://docs.gurbanisoul.com/api/changelog/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://api.gurbanisoul.com`
- group: auth
  href: https://artifacts.apis.io/gurbanisoul-com/security/gurbanisoul-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/gurbanisoul-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://gurbanisoul.com
- group: docs
  title: ''
  type: Documentation
  url: https://gurbanisoul.com/en/developers
- group: docs
  title: ''
  type: APIReference
  url: https://gurbanisoul.com/openapi/hukamnama.json
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://gurbanisoul.com/en/privacy
- group: operate
  title: ''
  type: Support
  url: https://gurbanisoul.com/en/support
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: 200
    url: https://gurbanisoul.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-08'
description: Gurbani Soul provides a free, public API delivering the daily Hukamnama from the Sri Harmandir Sahib in Amritsar. The service offers the complete verses of the Guru Granth Sahib Ji, cited by Ang, in JSON format without requiring authentication, keys, or accounts. It is intended for developers building applications that need authentic Sikh scripture content, and it is supported by a simple HTTP endpoint that returns the current day's text along with metadata.
image: https://gurbanisoul.com/og/v2/home.png
layout: provider
modified: '2026-12-08'
name: Gurbani Soul (Hukamnama API)
nav: Providers
network: true
overview: 'Gurbani Soul (Hukamnama API) is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Sikhism, Religion, and Scripture.


  The Gurbani Soul (Hukamnama API) catalog on APIs.io includes 1 Spectral governance ruleset.


  Gurbani Soul (Hukamnama API)''s developer surface includes changelog, documentation, API reference, support, and 14 more developer resources.'
random_paper: 39
rate_limits:
- limit_count: 1
  name: Gurbani Soul (Hukamnama API) Rate Limits
  slug: gurbanisoul-com-rate-limits
rules:
- authorship: generated
  effective_rule_count: 66
  extends:
  - spectral:oas
  name: Gurbani Soul (Hukamnama API) API Rules
  rule_count: 25
  severity_counts:
    error: 23
    hint: 0
    info: 1
    warn: 1
  slug: gurbanisoul-com-rules
score:
  band: emerging
  composite: 21.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.85
      facet: regulatory
      mean: 15.1
      score: 9.4
      weight: 0.15
    base: 21.85
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.99
  coverage:
    artifact_dirs: 16
    catalog_earned: 45.8
    catalog_earned_first_party: 8.0
    catalog_gap: 69.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 22.0
    contract_quality: 0.0
    developer_ergonomics: 30.2
    discoverability: 71.4
    operational_transparency: 33.3
  previous_composite: 21.0
  provenance:
    agentic_access: derived
    conformance: derived
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Gurbani Soul (Hukamnama API) Domain Security
  slug: gurbanisoul-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: gurbanisoul-com
tags:
- Company
- Sikhism
- Religion
- Scripture
website: https://gurbanisoul.com
---
