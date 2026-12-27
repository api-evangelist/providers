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
- description: Postie provides integration capabilities via its platform; no public machine‑readable API contract was found.
  name: Postie API
  slug: postie-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/postie/hosts/postie-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/postie-hosts.yml
- group: other
  href: https://artifacts.apis.io/postie/vendors/postie-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/postie-vendors.yml
- group: build
  href: https://artifacts.apis.io/postie/packages/postie-packages.yml
  title: ''
  type: SDKs
  url: packages/postie-packages.yml
- group: build
  href: https://artifacts.apis.io/postie/packages/postie-packages.yml
  title: ''
  type: Packages
  url: packages/postie-packages.yml
- group: operate
  title: ''
  type: StatusPage
  url: https://app.postie.com/status
- group: auth
  href: https://artifacts.apis.io/postie/security/postie-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/postie-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://postie.com/
- group: docs
  title: ''
  type: Documentation
  url: https://postie.com/learn/
- group: docs
  title: ''
  type: APIReference
  url: https://postie.com/integrations/
- group: start
  title: ''
  type: GettingStarted
  url: https://postie.com/get-postie/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://postie.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://postie.com/privacy-policy/
coverage:
  checked: '2026-12-19'
  detail: Documentation pages exist but no OpenAPI or other machine‑readable spec was found.
  evidence:
  - status: 200
    url: https://postie.com/integrations/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-19'
description: Postie is a direct mail platform that combines digital marketing capabilities with physical mail campaigns. Leveraging machine‑learning models, Postie creates look‑alike audiences, targets website visitors, and re‑engages CRM contacts through personalized direct‑mail pieces. The platform provides real‑time KPI dashboards showing conversion rates, cost per acquisition, return on ad spend, and other performance metrics, enabling marketers to measure and optimize offline campaigns with the same granularity as online ads. Postie’s suite includes prospecting, retargeting, audience segmentation, campaign execution, and detailed measurement, all integrated into a single dashboard for brands seeking to augment their digital strategy with high‑impact physical mail.
layout: provider
modified: '2026-12-19'
name: Postie
nav: Providers
network: true
overview: 'Postie is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Direct Mail, Audience Targeting, Campaign Measurement, and CRM Integration.


  Postie''s developer surface includes documentation, API reference, getting-started guide, and 9 more developer resources.'
random_paper: 20
score:
  band: emerging
  composite: 15.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 16.7
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.87
  coverage:
    artifact_dirs: 7
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 34.9
    discoverability: 44.6
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Postie Domain Security
  slug: postie-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: postie
tags:
- Direct Mail
- Audience Targeting
- Campaign Measurement
- CRM Integration
website: https://postie.com/
---
