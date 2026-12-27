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
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
  score: 15.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  title: ''
  type: Compliance
  url: https://trust.backstroke.com/
- group: agent
  href: https://artifacts.apis.io/backstroke/well-known/backstroke-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/backstroke-well-known.yml
- group: other
  href: https://artifacts.apis.io/backstroke/hosts/backstroke-hosts.yml
  title: ''
  type: Hosts
  url: hosts/backstroke-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.backstroke.com/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://www.backstroke.com/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.backstroke.com/privacy-policy
- group: other
  title: ''
  type: Leadership
  url: https://www.backstroke.com/team
- group: company
  title: ''
  type: Blog
  url: https://www.backstroke.com/blog
- group: auth
  href: https://artifacts.apis.io/backstroke/security/backstroke-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/backstroke-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/backstroke/security/backstroke-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/backstroke-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.backstroke.com/
- group: commercial
  href: https://artifacts.apis.io/backstroke/terms/backstroke-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/backstroke-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/backstroke/privacy/backstroke-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/backstroke-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/backstroke/eligibility/backstroke-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/backstroke-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/backstroke/ai-preferences/backstroke-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/backstroke-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/backstroke/data-license/backstroke-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/backstroke-data-license.yml
coverage:
  checked: 2026-09-27
  detail: OpenAPI endpoints on api.backstroke.com return 403, no machine‑readable spec found.
  evidence:
  - status: 403
    url: https://api.backstroke.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-09-27'
description: Backstroke is a company identified through the API Evangelist secondary-market harvest. It currently exists as a stub entry awaiting comprehensive profiling. No public website or API documentation has been located, and the company’s online presence appears minimal or undisclosed. Further investigation may be required to determine its services, target market, and technical offerings.
image: https://framerusercontent.com/assets/QjRrFjVeYl2KqPFPNZOMvouYk.png
layout: provider
modified: '2026-09-27'
name: Backstroke
nav: Providers
network: true
overview: 'Backstroke is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Technology, Data, and Services.


  Backstroke''s developer surface includes support, engineering blog, and 14 more developer resources.'
random_paper: 25
score:
  band: emerging
  composite: 15.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.71
      facet: regulatory
      mean: 15.1
      score: 19.8
      weight: 0.15
    base: 14.45
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.16
  coverage:
    artifact_dirs: 14
    catalog_earned: 22.0
    catalog_earned_first_party: 0.0
    catalog_gap: 93.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 41.1
    operational_transparency: 0.0
  previous_composite: 15.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 19.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/backstroke/backstroke-2026-10-11T101440.png
security:
- kind: domain-security
  name: Backstroke Domain Security
  slug: backstroke-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Backstroke Trust Center
  slug: backstroke-trust-center
  summary_line: SOC 2
slug: backstroke
tags:
- Company
- Technology
- Data
- Services
website: https://www.backstroke.com/
---
