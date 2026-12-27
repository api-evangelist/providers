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
- group: other
  href: https://artifacts.apis.io/fitia/hosts/fitia-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fitia-hosts.yml
- group: other
  href: https://artifacts.apis.io/fitia/vendors/fitia-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fitia-vendors.yml
- group: start
  title: ''
  type: Login
  url: https://dashboard.fitia.app/auth/login
- group: auth
  href: https://artifacts.apis.io/fitia/security/fitia-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fitia-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fitia.app/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://fitia.app/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fitia.app/privacy-policy/
- group: docs
  title: ''
  type: Documentation
  url: https://fitia.app/learn/
coverage:
  checked: '2026-12-16'
  detail: No machine‑readable API specification (OpenAPI/GraphQL/etc.) was found on any host.
  evidence:
  - status: dns_error
    url: https://api.fitia.app/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-16'
description: Fitia provides an AI‑powered calorie counter and personalized diet planning platform. Users can log meals, receive automatic shopping lists, adjust servings, and track nutrition metrics such as weight, body‑fat, and nutrient intake. The service offers a coach feature, proactive alerts, and integrates with mobile apps on iOS and Android. Fitia targets health‑conscious individuals seeking data‑driven diet guidance and supports multiple languages and regional calorie databases.
image: https://fitia.app/img/fitia_og.png
layout: provider
modified: '2026-12-16'
name: Fitia
nav: Providers
network: true
overview: 'Fitia is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Health, Nutrition, and Diet.


  Fitia''s developer surface includes documentation and 7 more developer resources.'
random_paper: 5
score:
  band: emerging
  composite: 11.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 12.1
      score: 7.7
      weight: 0.15
    base: 12.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.56
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 11.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Fitia Domain Security
  slug: fitia-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: fitia
tags:
- Company
- Artificial Intelligence
- Health
- Nutrition
- Diet
website: https://fitia.app/
---
