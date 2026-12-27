---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 1.8
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 0
  human_in_the_loop: 0
  name: PlainlyKit — Date API Agentic Access
  operation_count: 1
  slug: plainlykit-agentic-access
  summary_line: 1 operation
api_count: 1
apis:
- description: Add weeks to a Gregorian date and get resulting date, weekday, and elapsed days. No authentication required.
  name: Date API
  slug: date-api
artifact_total: 5
common:
- group: agent
  href: https://artifacts.apis.io/plainlykit/agentic-access/plainlykit-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/plainlykit-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/plainlykit/rules/plainlykit-rules.yml
  title: ''
  type: Spectral
  url: rules/plainlykit-rules.yml
- group: design
  href: https://artifacts.apis.io/plainlykit/json-ld/plainlykit-context.jsonld
  title: ''
  type: JSONLD
  url: json-ld/plainlykit-context.jsonld
- group: design
  href: https://artifacts.apis.io/plainlykit/vocabulary/plainlykit-vocabulary.yml
  title: ''
  type: Vocabulary
  url: vocabulary/plainlykit-vocabulary.yml
- group: design
  href: https://artifacts.apis.io/plainlykit/data-model/plainlykit-data-model.yml
  title: ''
  type: DataModel
  url: data-model/plainlykit-data-model.yml
- group: design
  href: https://artifacts.apis.io/plainlykit/conformance/plainlykit-conformance.yml
  title: ''
  type: Conformance
  url: conformance/plainlykit-conformance.yml
- group: other
  href: https://artifacts.apis.io/plainlykit/hosts/plainlykit-hosts.yml
  title: ''
  type: Hosts
  url: hosts/plainlykit-hosts.yml
- group: other
  href: https://artifacts.apis.io/plainlykit/vendors/plainlykit-vendors.yml
  title: ''
  type: Vendors
  url: vendors/plainlykit-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://plainlykit.com/privacy
- group: auth
  href: https://artifacts.apis.io/plainlykit/security/plainlykit-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/plainlykit-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://plainlykit.com
- group: docs
  title: ''
  type: Documentation
  url: https://plainlykit.com/developers
created: '2026-11-08'
description: PlainlyKit provides a free public Date API that adds a whole number of weeks to a given Gregorian date. The service returns the resulting date, the weekday, and the total elapsed days, all in JSON format. No API key, signup, or account is required, and the API operates over simple GET requests. It is intended for developers needing quick calendar arithmetic without authentication. The site also hosts a collection of other free online tools.
image: https://plainlykit.com/social-preview.png
jsonld:
- class_count: 1
  name: Plainlykit Context
  property_count: 4
  slug: plainlykit-context
layout: provider
modified: '2026-11-08'
name: PlainlyKit — Date API
nav: Providers
network: true
overview: 'PlainlyKit — Date API is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Date, Calendar, Free, and Public.


  The PlainlyKit — Date API catalog on APIs.io includes 1 JSON-LD context and 1 Spectral governance ruleset.


  PlainlyKit — Date API''s developer surface includes documentation and 11 more developer resources.'
random_paper: 9
rules:
- authorship: generated
  effective_rule_count: 87
  extends:
  - spectral:oas
  name: PlainlyKit — Date API API Rules
  rule_count: 46
  severity_counts:
    error: 44
    hint: 0
    info: 1
    warn: 1
  slug: plainlykit-rules
score:
  band: emerging
  composite: 13.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.85
      facet: regulatory
      mean: 15.1
      score: 9.4
      weight: 0.15
    base: 14.78
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.93
  coverage:
    artifact_dirs: 15
    catalog_earned: 47.8
    catalog_earned_first_party: 0.0
    catalog_gap: 67.3
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 22.0
    contract_quality: 7.9
    developer_ergonomics: 9.3
    discoverability: 66.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.9
  provenance:
    agentic_access: derived
    conformance: derived
    mcp: unknown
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
  name: PlainlyKit — Date API Domain Security
  slug: plainlykit-domain-security
  summary_line: TLSv1.3
slug: plainlykit
tags:
- Company
- Date
- Calendar
- Free
- Public
website: https://plainlykit.com
---
