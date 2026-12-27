---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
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
    openapi_examples: partial
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: false
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.9
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 22
  human_in_the_loop: 7
  name: Voltage Park Agentic Access
  operation_count: 48
  slug: voltage-park-agentic-access
  summary_line: 48 operations · 22 acting · 7 human-in-the-loop
api_count: 1
apis:
- baseURL: https://cloud-api.voltagepark.com/api/v1
  baseurl_source: declared
  conformant_ops: 1
  description: Provision and manage multi-node bare-metal GPU rentals and clusters.
  name: Voltage Park Bare Metal API
  slug: voltage-park-bare-metal-api
- baseURL: https://cloud-api.voltagepark.com/api/v1
  baseurl_source: declared
  description: Hourly rates and historical billing transactions.
  name: Voltage Park Billing API
  slug: voltage-park-billing-api
- baseURL: https://cloud-api.voltagepark.com/api/v1
  baseurl_source: declared
  conformant_ops: 2
  description: Locations, host nodes, and instant-deploy presets.
  name: Voltage Park Locations API
  slug: voltage-park-locations-api
- baseURL: https://cloud-api.voltagepark.com/api/v1
  baseurl_source: declared
  description: Organization details, address, and SSH keys.
  name: Voltage Park Organization API
  slug: voltage-park-organization-api
- baseURL: https://cloud-api.voltagepark.com/api/v1
  baseurl_source: declared
  description: Shared storage volumes attachable to bare-metal rentals.
  name: Voltage Park Storage API
  slug: voltage-park-storage-api
- baseURL: https://cloud-api.voltagepark.com/api/v1
  baseurl_source: declared
  description: Validate cloud-init scripts before deployment.
  name: Voltage Park Validation API
  slug: voltage-park-validation-api
- baseURL: https://cloud-api.voltagepark.com/api/v1
  baseurl_source: declared
  conformant_ops: 1
  description: Deploy and manage on-demand GPU virtual machines and instant VMs.
  name: Voltage Park Virtual Machines API
  slug: voltage-park-virtual-machines-api
artifact_total: 23
collections:
- collection_type: open
  name: Voltage Park On-Demand Bare Metal API
  slug: open-voltage-park-bare-metal-api
- collection_type: open
  name: Voltage Park On-Demand Bare Metal Billing API
  slug: open-voltage-park-billing-api
- collection_type: open
  name: Voltage Park On-Demand Bare Metal Locations API
  slug: open-voltage-park-locations-api
- collection_type: open
  name: Voltage Park On-Demand Bare Metal Organization API
  slug: open-voltage-park-organization-api
- collection_type: open
  name: Voltage Park On-Demand Bare Metal Storage API
  slug: open-voltage-park-storage-api
- collection_type: open
  name: Voltage Park On-Demand Bare Metal Validation API
  slug: open-voltage-park-validation-api
- collection_type: open
  name: Voltage Park On-Demand Bare Metal Virtual Machines API
  slug: open-voltage-park-virtual-machines-api
- collection_type: open
  name: Voltage Park On-Demand API
  slug: open-voltage-park
common:
- group: commercial
  title: ''
  type: Pricing
  url: https://voltagepark.com/pricing?tier=on-demand
- group: other
  href: https://artifacts.apis.io/voltage-park/capabilities/voltage-park-capability-edges.yml
  title: Voltage Park Business Capability Map
  type: CapabilityMap
  url: capabilities/voltage-park-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/voltage-park/agentic-access/voltage-park-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/voltage-park-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/voltage-park/security/voltage-park-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/voltage-park-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/voltage-park/security/voltage-park-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/voltage-park-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/voltage-park/authentication/voltage-park-authentication.yml
  title: ''
  type: Authentication
  url: authentication/voltage-park-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/voltage-park
- group: company
  title: ''
  type: Website
  url: https://www.voltagepark.com
- group: docs
  title: ''
  type: Documentation
  url: https://docs.voltagepark.com
- group: commercial
  href: https://artifacts.apis.io/voltage-park/plans/voltage-park-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/voltage-park-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/voltage-park/rate-limits/voltage-park-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/voltage-park-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/voltage-park/finops/voltage-park-finops.yml
  title: ''
  type: FinOps
  url: finops/voltage-park-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.voltagepark.com/blog/rss.xml
- group: other
  href: https://artifacts.apis.io/voltage-park/compliance/voltage-park-compliance.yml
  title: ''
  type: Attestations
  url: compliance/voltage-park-compliance.yml
created: '2026-06-21'
description: Voltage Park is a GPU cloud offering on-demand and reserved NVIDIA H100 and H200 clusters as bare metal and virtual machines. Its On-Demand API (served at cloud-api.voltagepark.com, running on TensorDock infrastructure) lets developers deploy and manage instant VMs, bare-metal GPU rentals, SSH keys, shared storage, and billing programmatically with bearer-token authentication.
finops:
- has_sources: true
  method: generated
  name: Voltage Park Finops
  primary_unit: ''
  service_category: Compute
  slug: voltage-park-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/voltage-park.png
layout: provider
modified: '2026-06-21'
name: Voltage Park
nav: Providers
network: true
overview: 'Voltage Park publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 7 APIs, including Bare Metal API, Billing API, Locations API, and 4 more. Tagged areas include GPU, Cloud, AI Infrastructure, H100, and H200.


  The Voltage Park catalog on APIs.io includes 1 Spectral governance ruleset.


  Voltage Park''s developer surface includes pricing, authentication, documentation, engineering blog, and 10 more developer resources.'
plans:
- name: Voltage Park Plans Pricing
  plan_count: 4
  slug: voltage-park-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 5
  name: Voltage Park Rate Limits
  slug: voltage-park-rate-limits
rules:
- authorship: generated
  effective_rule_count: 98
  extends:
  - spectral:oas
  name: Voltage Park API Rules
  rule_count: 57
  severity_counts:
    error: 52
    hint: 0
    info: 1
    warn: 4
  slug: voltage-park-rules
score:
  band: thin
  composite: 35.6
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
    base: 34.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.58
  coverage:
    artifact_dirs: 19
    catalog_earned: 56.5
    catalog_earned_first_party: 12.0
    catalog_gap: 58.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 44.7
    contract_governance: 13.6
    contract_quality: 53.4
    developer_ergonomics: 15.1
    discoverability: 66.1
    operational_transparency: 7.1
  previous_composite: 35.6
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 7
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
screenshot: https://apis.io/screenshots/voltage-park/voltage-park-2026-09-02T170221.png
security:
- kind: authentication
  name: Voltage Park Authentication
  slug: voltage-park-authentication
  summary_line: http · 1 scheme
- kind: domain-security
  name: Voltage Park Domain Security
  slug: voltage-park-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Voltage Park Trust Center
  slug: voltage-park-trust-center
  summary_line: SOC 2, ISO 27001, HIPAA
slug: voltage-park
tags:
- GPU
- Cloud
- AI Infrastructure
- H100
- H200
- Bare Metal
website: https://www.voltagepark.com
---
