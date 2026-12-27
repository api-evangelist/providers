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
    agent_skills: verified
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: bearer
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: true
    dynamic_client_registration: false
    error_semantics: verified
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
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
  score: 37.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 78
  human_in_the_loop: 3
  name: Metronome Agentic Access
  operation_count: 133
  slug: metronome-agentic-access
  summary_line: 133 operations · 78 acting · 3 human-in-the-loop
api_count: 1
apis:
- baseURL: https://api.metronome.com
  baseurl_source: declared
  description: '[Alerts](https://docs.metronome.com/connecting-metronome/alerts/) monitor customer spending, balances, and other billing factors. Use these endpoints to create, retrieve, and archive customer alerts. '
  name: Metronome Alerts API
  slug: metronome-alerts-api
- baseURL: https://api.metronome.com
  baseurl_source: declared
  description: The Billable Metrics API from Metronome — 5 operation(s) for billable metrics.
  name: Metronome Billable Metrics API
  slug: metronome-billable-metrics-api
- baseURL: https://api.metronome.com
  baseurl_source: declared
  description: A contract defines a customer’s products, pricing, discounts, commitments, and more. Use these endpoints to create and update contracts data.
  name: Metronome Contracts API
  slug: metronome-contracts-api
- baseURL: https://api.metronome.com
  baseurl_source: declared
  description: Credits and commits are used to manage customer balances.
  name: Metronome Credits and commits API
  slug: metronome-credits-and-commits-api
- baseURL: https://api.metronome.com
  baseurl_source: declared
  description: '[Custom fields](https://docs.metronome.com/integrations/custom-fields/) enable adding additional data to Metronome entities. Use these endpoints to create, retrieve, update, and delete custom fields.'
  name: Metronome Custom fields API
  slug: metronome-custom-fields-api
- baseURL: https://api.metronome.com
  baseurl_source: declared
  description: '[Customers](https://docs.metronome.com/provisioning/create-customers/) in Metronome represent your users for all billing and reporting. Use these endpoints to create, retrieve, update, and archive cus'
  name: Metronome Customers API
  slug: metronome-customers-api
- baseURL: https://api.metronome.com
  baseurl_source: declared
  description: The Integrations API from Metronome — 1 operation(s) for integrations.
  name: Metronome Integrations API
  slug: metronome-integrations-api
- baseURL: https://api.metronome.com
  baseurl_source: declared
  description: '[Invoices](https://docs.metronome.com/invoicing/) reflect how much a customer spent during a period, which is the basis for billing. Metronome automatically generates invoices based upon your pricing,'
  name: Metronome Invoices API
  slug: metronome-invoices-api
- baseURL: https://api.metronome.com
  baseurl_source: declared
  description: Named schedules are used for storing custom data that can change over time. Named schedules are often used in custom pricing logic.
  name: Metronome Named schedules API
  slug: metronome-named-schedules-api
- baseURL: https://api.metronome.com
  baseurl_source: declared
  description: The Notifications API from Metronome — 6 operation(s) for notifications.
  name: Metronome Notifications API
  slug: metronome-notifications-api
- baseURL: https://api.metronome.com
  baseurl_source: declared
  description: The Packages API from Metronome — 3 operation(s) for packages.
  name: Metronome Packages API
  slug: metronome-packages-api
- baseURL: https://api.metronome.com
  baseurl_source: declared
  description: The Payments API from Metronome — 3 operation(s) for payments.
  name: Metronome Payments API
  slug: metronome-payments-api
- baseURL: https://api.metronome.com
  baseurl_source: declared
  description: Products are the items that customers purchase.
  name: Metronome Products API
  slug: metronome-products-api
- baseURL: https://api.metronome.com
  baseurl_source: declared
  description: Rate cards are used to define default pricing for products.
  name: Metronome Rate cards API
  slug: metronome-rate-cards-api
- baseURL: https://api.metronome.com
  baseurl_source: declared
  description: '[Security](https://docs.metronome.com/developer-resources/security/) endpoints allow you to retrieve security-related data.'
  name: Metronome Security API
  slug: metronome-security-api
- baseURL: https://api.metronome.com
  baseurl_source: declared
  description: Use these endpoints to configure a billing API key, a webhook secret, or invoice finalization behavior.
  name: Metronome Settings API
  slug: metronome-settings-api
- baseURL: https://api.metronome.com
  baseurl_source: declared
  description: The Threshold billing API from Metronome — 1 operation(s) for threshold billing.
  name: Metronome Threshold billing API
  slug: metronome-threshold-billing-api
- baseURL: https://api.metronome.com
  baseurl_source: declared
  description: '[Usage events](https://docs.metronome.com/connecting-metronome/send-usage-data/) are the basis for billable metrics. Use these endpoints to send usage events to Metronome and retrieve aggregated event'
  name: Metronome Usage API
  slug: metronome-usage-api
artifact_total: 45
collections:
- collection_type: open
  name: Metronome Alerts API
  slug: open-metronome-alerts-api
- collection_type: open
  name: Metronome Alerts Billable Metrics API
  slug: open-metronome-billable-metrics-api
- collection_type: open
  name: Metronome Alerts Contracts API
  slug: open-metronome-contracts-api
- collection_type: open
  name: Metronome Alerts Credits and commits API
  slug: open-metronome-credits-and-commits-api
- collection_type: open
  name: Metronome Alerts Custom fields API
  slug: open-metronome-custom-fields-api
- collection_type: open
  name: Metronome Alerts Customers API
  slug: open-metronome-customers-api
- collection_type: open
  name: Metronome Alerts Integrations API
  slug: open-metronome-integrations-api
- collection_type: open
  name: Metronome Alerts Invoices API
  slug: open-metronome-invoices-api
- collection_type: open
  name: Metronome Alerts Named schedules API
  slug: open-metronome-named-schedules-api
- collection_type: open
  name: Metronome Alerts Notifications API
  slug: open-metronome-notifications-api
- collection_type: open
  name: Metronome Alerts Packages API
  slug: open-metronome-packages-api
- collection_type: open
  name: Metronome Alerts Payments API
  slug: open-metronome-payments-api
- collection_type: open
  name: Metronome Alerts Products API
  slug: open-metronome-products-api
- collection_type: open
  name: Metronome Alerts Rate cards API
  slug: open-metronome-rate-cards-api
- collection_type: open
  name: Metronome Alerts Security API
  slug: open-metronome-security-api
- collection_type: open
  name: Metronome Alerts Settings API
  slug: open-metronome-settings-api
- collection_type: open
  name: Metronome Alerts Threshold billing API
  slug: open-metronome-threshold-billing-api
- collection_type: open
  name: Metronome Alerts Usage API
  slug: open-metronome-usage-api
- collection_type: open
  name: Metronome
  slug: open-metronome
common:
- group: commercial
  href: https://artifacts.apis.io/metronome/plans/metronome-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/metronome-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/metronome/rate-limits/metronome-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/metronome-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/metronome/finops/metronome-finops.yml
  title: ''
  type: FinOps
  url: finops/metronome-finops.yml
- group: other
  href: https://artifacts.apis.io/metronome/capabilities/metronome-capability-edges.yml
  title: Metronome Business Capability Map
  type: CapabilityMap
  url: capabilities/metronome-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/metronome/agentic-access/metronome-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/metronome-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/metronome/security/metronome-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/metronome-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/metronome/security/metronome-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/metronome-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/metronome/authentication/metronome-authentication.yml
  title: ''
  type: Authentication
  url: authentication/metronome-authentication.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Metronome-Industries
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/getmetronome
- group: company
  title: ''
  type: Website
  url: https://metronome.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.metronome.com/
- group: operate
  title: ''
  type: StatusPage
  url: https://status.metronome.com/
- group: agent
  title: ''
  type: LlmsText
  url: https://docs.metronome.com/llms.txt
- group: company
  title: ''
  type: Blog
  url: https://metronome.com/blog
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/metronome-industries/ai
created: '2026-03-27'
description: Metronome is a usage-based billing platform providing real-time metering, pricing, invoicing, and revenue recognition for API and cloud services.
finops:
- has_sources: false
  method: generated
  name: Metronome Finops
  primary_unit: request
  service_category: API
  slug: metronome-finops
  template: true
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/metronome.png
layout: provider
modified: '2026-05-19'
name: Metronome
nav: Providers
network: true
overview: 'Metronome publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 18 APIs, including Alerts API, Billable Metrics API, Contracts API, and 15 more. Tagged areas include Billing, FinOps, Metering, Pricing, and Usage-Based Billing.


  The Metronome catalog on APIs.io includes 1 Spectral governance ruleset.


  Metronome''s developer surface includes authentication, documentation, engineering blog, and 13 more developer resources.'
plans:
- name: Metronome Plans Pricing
  plan_count: 3
  slug: metronome-plans-pricing
random_paper: 22
rate_limits:
- limit_count: 5
  name: Metronome Rate Limits
  slug: metronome-rate-limits
rules:
- authorship: generated
  effective_rule_count: 92
  extends:
  - spectral:oas
  name: Metronome API Rules
  rule_count: 51
  severity_counts:
    error: 37
    hint: 0
    info: 4
    warn: 10
  slug: metronome-rules
score:
  band: thin
  composite: 38.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 15.1
      score: 12.4
      weight: 0.15
    - against: peer mean
      contribution: 1.51
      facet: upsert
      mean: 7.06
      score: 22.2
      weight: 0.1
    base: 37.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.6
  coverage:
    artifact_dirs: 18
    catalog_earned: 42.5
    catalog_earned_first_party: 0.0
    catalog_gap: 72.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 13.6
    contract_quality: 60.9
    developer_ergonomics: 41.2
    discoverability: 64.3
    operational_transparency: 26.2
  previous_composite: 38.6
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 18
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 22.2
screenshot: https://apis.io/screenshots/metronome/metronome-2026-06-20T185311.png
security:
- kind: authentication
  name: Metronome Authentication
  slug: metronome-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Metronome Domain Security
  slug: metronome-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Metronome Trust Center
  slug: metronome-trust-center
  summary_line: SOC 2, ISO 27001, PCI DSS
slug: metronome
tags:
- Billing
- FinOps
- Metering
- Pricing
- Usage-Based Billing
website: https://metronome.com/
---
