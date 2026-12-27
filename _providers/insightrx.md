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
- group: operate
  title: ''
  type: Support
  url: https://www.insight-rx.com/platform/support
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.insight-rx.com/privacy-policy?hsLang=en
- group: other
  title: ''
  type: Leadership
  url: https://www.insight-rx.com/leadership
- group: company
  title: ''
  type: Blog
  url: https://blog.insight-rx.com/resources?hsLang=en
- group: docs
  title: ''
  type: Documentation
  url: https://docs.insight-rx.com/
- group: other
  href: https://artifacts.apis.io/insightrx/hosts/insightrx-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/insightrx-hosts.yml
- group: other
  href: https://artifacts.apis.io/insightrx/vendors/insightrx-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/insightrx-vendors.yml
- group: auth
  href: https://artifacts.apis.io/insightrx/security/insightrx-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/insightrx-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.insight-rx.com
coverage:
  checked: '2026-12-23'
  detail: Docs at https://docs.insight-rx.com return HTML without a machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://docs.insight-rx.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-04'
description: InsightRX develops AI‑powered precision‑medicine software for health‑system providers and life‑sciences organizations. For providers it offers Bayesian model‑informed dosing (InsightRX Nova), real‑time clinical analytics (InsightRX Apollo), and a library of validated drug modules to support individualized therapy. For life‑sciences customers it provides a precision‑dosing app for clinical trials (Nova) and an AI‑native PK/PD modeling and simulation environment (Astra).
image: https://www.insight-rx.com/hubfs/insightrx-social-default.png
layout: provider
modified: '2026-12-04'
name: InsightRx
nav: Providers
network: true
overview: 'InsightRx is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Precision Medicine, Bayesian dosing, Clinical Analytics, drug modules, and Life Sciences.


  InsightRx''s developer surface includes support, engineering blog, documentation, and 6 more developer resources.'
random_paper: 32
score:
  band: minimal
  composite: 8.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 12.1
      score: 4.8
      weight: 0.15
    base: 9.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.87
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 8.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 50.0
    operational_transparency: 0.0
  previous_composite: 0.9
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/insightrx/insightrx-2026-12-08T220735.png
security:
- kind: domain-security
  name: InsightRx Domain Security
  slug: insightrx-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: insightrx
tags:
- Precision Medicine
- Bayesian dosing
- Clinical Analytics
- drug modules
- Life Sciences
- PK/PD modeling
- health system integration
website: https://www.insight-rx.com
---
