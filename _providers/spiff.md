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
- group: agent
  href: https://artifacts.apis.io/spiff/llms/spiff-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/spiff-llms.txt
- group: other
  href: https://artifacts.apis.io/spiff/hosts/spiff-hosts.yml
  title: ''
  type: Hosts
  url: hosts/spiff-hosts.yml
- group: other
  href: https://artifacts.apis.io/spiff/vendors/spiff-vendors.yml
  title: ''
  type: Vendors
  url: vendors/spiff-vendors.yml
- group: other
  title: Salesforce
  type: ParentCompany
  url: https://apis.io/providers/salesforce/
- group: auth
  href: https://artifacts.apis.io/spiff/security/spiff-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/spiff-domain-security.yml
- group: company
  title: Salesforce Spiff
  type: Website
  url: https://www.salesforce.com/sales/incentive-compensation-management/
coverage:
  checked: '2026-11-25'
  detail: Spiff was absorbed into Salesforce Sales Cloud after its 2024 acquisition; spiff.com no longer resolves and www.spiff.com and app.spiff.com 301 to the Salesforce Spiff product page, leaving no independent Spiff API, docs or contract.
  evidence:
  - status: 200
    url: https://www.spiff.com
  - status: 200
    url: https://app.spiff.com
  - status: 0
    url: https://api.spiff.com/
  reason: defunct
  state: none
created: '2026-07-17'
description: Spiff was a sales commission and incentive compensation management (ICM) platform that automated commission calculations, gave sales reps real-time earnings visibility, and streamlined finance-side reconciliation for revenue teams. Founded in Utah and backed by Lightspeed Venture Partners and Norwest Venture Partners, Spiff was acquired by Salesforce in 2024 and folded into Sales Cloud as "Salesforce Spiff" / Incentive Compensation Management. As of this profile the standalone spiff.com and app.spiff.com properties redirect to salesforce.com, and no independent Spiff public API, developer portal, documentation, or OpenAPI surface remains discoverable — its capabilities are now delivered through the Salesforce platform.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/spiff.png
layout: provider
modified: '2026-11-25'
name: Spiff
nav: Providers
network: true
overview: Spiff is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Sales, Commissions, Incentive Compensation, and Compensation Management.
random_paper: 16
score:
  band: minimal
  composite: 3.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.6
      facet: regulatory
      mean: 15.1
      score: 4.4
      weight: 0.15
    base: 5.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.94
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 3.9
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 4.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Spiff Domain Security
  slug: spiff-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: spiff
tags:
- Company
- Sales
- Commissions
- Incentive Compensation
- Compensation Management
- Revenue Operations
- Sales Performance
- Acquired
website: https://www.salesforce.com/sales/incentive-compensation-management/
---
