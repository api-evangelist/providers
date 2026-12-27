---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-ready
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 32.0
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 14
  human_in_the_loop: 0
  name: OpenMeter Agentic Access
  operation_count: 36
  slug: openmeter-agentic-access
  summary_line: 36 operations · 14 acting
api_count: 1
apis:
- baseURL: https://openmeter.cloud/api/v1
  baseurl_source: declared
  description: Billing profiles, invoices, and customer overrides.
  name: OpenMeter Billing API
  slug: openmeter-billing-api
- baseURL: https://openmeter.cloud/api/v1
  baseurl_source: declared
  description: Customers used for entitlements, subscriptions, and billing.
  name: OpenMeter Customers API
  slug: openmeter-customers-api
- baseURL: https://openmeter.cloud/api/v1
  baseurl_source: declared
  description: Metered, boolean, and static entitlements that gate access.
  name: OpenMeter Entitlements API
  slug: openmeter-entitlements-api
- baseURL: https://openmeter.cloud/api/v1
  baseurl_source: declared
  description: Ingest usage events as CloudEvents and list ingested events.
  name: OpenMeter Events API
  slug: openmeter-events-api
- baseURL: https://openmeter.cloud/api/v1
  baseurl_source: declared
  description: Features that entitlements are attached to.
  name: OpenMeter Features API
  slug: openmeter-features-api
- baseURL: https://openmeter.cloud/api/v1
  baseurl_source: declared
  description: Usage grants that top up metered entitlement balances.
  name: OpenMeter Grants API
  slug: openmeter-grants-api
- baseURL: https://openmeter.cloud/api/v1
  baseurl_source: declared
  description: Define meters that aggregate events and query usage.
  name: OpenMeter Meters API
  slug: openmeter-meters-api
- baseURL: https://openmeter.cloud/api/v1
  baseurl_source: declared
  description: Notification channels, rules, and events for usage-driven alerts.
  name: OpenMeter Notifications API
  slug: openmeter-notifications-api
- baseURL: https://openmeter.cloud/api/v1
  baseurl_source: declared
  description: Product catalog plans for subscriptions.
  name: OpenMeter Plans API
  slug: openmeter-plans-api
- baseURL: https://openmeter.cloud/api/v1
  baseurl_source: declared
  description: Subjects that usage is metered against.
  name: OpenMeter Subjects API
  slug: openmeter-subjects-api
artifact_total: 29
collections:
- collection_type: open
  name: OpenMeter Billing API
  slug: open-openmeter-billing-api
- collection_type: open
  name: OpenMeter Billing Customers API
  slug: open-openmeter-customers-api
- collection_type: open
  name: OpenMeter Billing Entitlements API
  slug: open-openmeter-entitlements-api
- collection_type: open
  name: OpenMeter Billing Events API
  slug: open-openmeter-events-api
- collection_type: open
  name: OpenMeter Billing Features API
  slug: open-openmeter-features-api
- collection_type: open
  name: OpenMeter Billing Grants API
  slug: open-openmeter-grants-api
- collection_type: open
  name: OpenMeter Billing Meters API
  slug: open-openmeter-meters-api
- collection_type: open
  name: OpenMeter Billing Notifications API
  slug: open-openmeter-notifications-api
- collection_type: open
  name: OpenMeter Billing Plans API
  slug: open-openmeter-plans-api
- collection_type: open
  name: OpenMeter Billing Subjects API
  slug: open-openmeter-subjects-api
- collection_type: open
  name: OpenMeter API
  slug: open-openmeter
common:
- group: company
  title: ''
  type: Blog
  url: https://openmeter.io/blog
- group: company
  title: ''
  type: BlogRSS
  url: https://openmeter.io/blog/rss.xml
- group: other
  href: https://artifacts.apis.io/openmeter/capabilities/openmeter-capability-edges.yml
  title: OpenMeter Business Capability Map
  type: CapabilityMap
  url: capabilities/openmeter-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/openmeter/agentic-access/openmeter-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/openmeter-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/openmeter/security/openmeter-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/openmeter-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/openmeter/security/openmeter-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/openmeter-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/openmeter/authentication/openmeter-authentication.yml
  title: ''
  type: Authentication
  url: authentication/openmeter-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/openmeterio
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/openmeter
- group: company
  title: ''
  type: Website
  url: https://openmeter.io/
- group: docs
  title: ''
  type: Documentation
  url: https://openmeter.io/docs
- group: commercial
  href: https://artifacts.apis.io/openmeter/plans/openmeter-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/openmeter-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/openmeter/rate-limits/openmeter-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/openmeter-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/openmeter/finops/openmeter-finops.yml
  title: ''
  type: FinOps
  url: finops/openmeter-finops.yml
- group: design
  title: ''
  type: SpectralRules
  url: https://github.com/openmeterio/openmeter/blob/e00163c4b8a0726198c95a9ccb158d38ea8c05b8/.spectral.yaml
- group: other
  href: https://artifacts.apis.io/openmeter/compliance/openmeter-compliance.yml
  title: ''
  type: Attestations
  url: compliance/openmeter-compliance.yml
created: '2026-07-01'
description: OpenMeter is open-source usage metering and billing for AI and API products. It ingests usage events as CloudEvents, aggregates them through meters, answers usage queries, and turns that usage into entitlements, balances, grants, usage-driven notifications, and Stripe-backed billing. Available as an open-source project and as OpenMeter Cloud with a Bearer-token REST API at https://openmeter.cloud/api/v1.
finops:
- has_sources: true
  method: generated
  name: OpenMeter Finops
  primary_unit: ''
  service_category: Analytics and Metering
  slug: openmeter-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/openmeter.png
layout: provider
modified: '2026-10-06'
name: OpenMeter
nav: Providers
network: true
overview: 'OpenMeter publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 10 APIs, including Billing API, Customers API, Entitlements API, and 7 more. Tagged areas include Usage Metering, Billing, Entitlements, CloudEvents, and Open Source.


  The OpenMeter catalog on APIs.io includes 1 Spectral governance ruleset.


  OpenMeter''s developer surface includes engineering blog, authentication, documentation, and 13 more developer resources.'
plans:
- name: OpenMeter Plans Pricing
  plan_count: 4
  slug: openmeter-plans-pricing
random_paper: 15
rate_limits:
- limit_count: 3
  name: OpenMeter Rate Limits
  slug: openmeter-rate-limits
rules:
- authorship: provider
  effective_rule_count: 41
  extends:
  - spectral:oas
  name: OpenMeter — openmeter rules
  rule_count: 0
  severity_counts:
    error: 0
    hint: 0
    info: 0
    warn: 0
  slug: openmeter-openmeter-spectral-rules
score:
  band: thin
  composite: 33.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.38
      facet: regulatory
      mean: 15.1
      score: 12.6
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 32.52
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 33.66
  coverage:
    artifact_dirs: 17
    catalog_earned: 48.0
    catalog_earned_first_party: 5.0
    catalog_gap: 67.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 15.2
    contract_quality: 48.6
    developer_ergonomics: 31.4
    discoverability: 73.2
    operational_transparency: 11.9
  previous_composite: 33.7
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 10
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/openmeter/openmeter-2026-08-07T190632.png
security:
- kind: authentication
  name: OpenMeter Authentication
  slug: openmeter-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: OpenMeter Domain Security
  slug: openmeter-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: OpenMeter Trust Center
  slug: openmeter-trust-center
  summary_line: SOC 2
slug: openmeter
tags:
- Usage Metering
- Billing
- Entitlements
- CloudEvents
- Open Source
- Artificial Intelligence
- Usage-Based Billing
website: https://openmeter.io/
---
