---
access_model:
  confidence: high
  label: Paid · Open access
  onboarding: open
  pricing: paid
  public: true
  source:
  - plans
  - authentication
  - rate-limits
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
    auth_clarity: bearer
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
  score: 4.9
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 5
common:
- group: company
  title: ''
  type: BlogRSS
  url: https://www.voltaiq.com/blog/rss.xml
- group: auth
  href: https://artifacts.apis.io/voltaiq/security/voltaiq-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/voltaiq-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/voltaiq/security/voltaiq-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/voltaiq-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.voltaiq.com/
- group: company
  title: ''
  type: Blog
  url: https://www.voltaiq.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://www.voltaiq.com/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.voltaiq.com/privacy-policy
- group: operate
  title: ''
  type: Support
  url: https://www.voltaiq.com/contact-us
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Voltaiq
- group: auth
  title: ''
  type: Compliance
  url: https://www.voltaiq.com/security
- group: design
  href: https://artifacts.apis.io/voltaiq/conformance/voltaiq-conformance.yml
  title: ''
  type: Conformance
  url: conformance/voltaiq-conformance.yml
- group: design
  href: https://artifacts.apis.io/voltaiq/lifecycle/voltaiq-lifecycle.yml
  title: ''
  type: Lifecycle
  url: lifecycle/voltaiq-lifecycle.yml
- group: auth
  href: https://artifacts.apis.io/voltaiq/authentication/voltaiq-authentication.yml
  title: ''
  type: Authentication
  url: authentication/voltaiq-authentication.yml
- group: build
  href: https://artifacts.apis.io/voltaiq/packages/voltaiq-packages.yml
  title: ''
  type: Packages
  url: packages/voltaiq-packages.yml
- group: build
  href: https://artifacts.apis.io/voltaiq/packages/voltaiq-packages.yml
  title: ''
  type: SDKs
  url: packages/voltaiq-packages.yml
- group: commercial
  href: https://artifacts.apis.io/voltaiq/plans/voltaiq-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/voltaiq-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/voltaiq/rate-limits/voltaiq-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/voltaiq-rate-limits.yml
- group: agent
  href: https://artifacts.apis.io/voltaiq/llms/voltaiq-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/voltaiq-llms.txt
- group: other
  href: https://artifacts.apis.io/voltaiq/privacy/voltaiq-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/voltaiq-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/voltaiq/compliance/voltaiq-compliance.yml
  title: ''
  type: Attestations
  url: compliance/voltaiq-compliance.yml
coverage:
  checked: '2026-09-04'
  detail: Voltaiq markets "an API that enables flexible custom integrations" but ships every customer into its own single-tenant AWS VPC with no shared API host, and its security page ends the integration section with "Full technical documentation is available upon request" - so the reference and any contract exist only for an account holder.
  evidence:
  - status: 200
    url: https://www.voltaiq.com/security
  - status: 404
    url: https://www.voltaiq.com/openapi.json
  - status: 0
    url: https://api.voltaiq.com/
  - status: 0
    url: https://docs.voltaiq.com/
  reason: customer-only-docs
  state: gated
created: '2026-09-04'
description: 'Voltaiq is an enterprise battery intelligence (EBI) software company that automatically collects, cleans and harmonizes data from battery test equipment, production lines and fielded systems into a single searchable data core, then extracts electrochemical quality indicators, KPIs and traceability for battery R&D, product development, manufacturing and in-field applications. The platform ships no-code dashboards, an Analytics Studio Python data-science environment, and pre-built integrations with industry-standard cyclers (NOVONIX, MACCOR, Arbin, Biologic, Bitrode, Digatron, Neware, Gamry, Chroma, Keysight) alongside LIMS, MES and BI tools. Voltaiq states it offers "an API that enables flexible custom integrations", but every customer system is deployed into its own single-tenant AWS VPC and the company publishes no public developer portal, API reference or machine-readable contract: its security page says "Full technical documentation is available upon request."'
image: https://www.voltaiq.com/hubfs/Featured%20Images/Voltaiq%20Featured%20Image%20%5BFeatured%20Image%5D.png
layout: provider
modified: '2026-10-06'
name: Voltaiq
nav: Providers
network: true
overview: 'Voltaiq is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Batteries, Energy Storage, Manufacturing, and Analytics.


  Voltaiq''s developer surface includes engineering blog, pricing, support, authentication, and 16 more developer resources.'
plans:
- name: Voltaiq Plans Pricing
  plan_count: 3
  slug: voltaiq-plans-pricing
random_paper: 8
rate_limits:
- limit_count: 0
  name: Voltaiq Rate Limits
  slug: voltaiq-rate-limits
score:
  band: thin
  composite: 27.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.93
      facet: regulatory
      mean: 13.2
      score: 19.4
      weight: 0.15
    base: 26.23
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.16
  coverage:
    artifact_dirs: 16
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 55.4
    operational_transparency: 4.8
  previous_composite: 27.2
  provenance:
    conformance: first-party
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: EU
      standard: gdpr
    jurisdictions_satisfied: 1
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 19.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/voltaiq/voltaiq-2026-10-11T133112.png
security:
- kind: authentication
  name: Voltaiq Authentication
  slug: voltaiq-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: Voltaiq Domain Security
  slug: voltaiq-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Voltaiq Trust Center
  slug: voltaiq-trust-center
  summary_line: SOC 2 Type II, GDPR, ITAR
slug: voltaiq
tags:
- Company
- Batteries
- Energy Storage
- Manufacturing
- Analytics
- Industrial IoT
- Data Management
- Quality
- Electric Vehicles
- Enterprise Software
website: https://www.voltaiq.com/
---
