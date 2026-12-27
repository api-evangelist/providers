---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
  public: false
  source:
  - plans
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
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.6
  scored_at: '2026-12-26'
api_count: 1
artifact_total: 5
collections:
- collection_type: open
  name: Carbon Direct API
  slug: open-carbon-direct
common:
- group: design
  href: https://artifacts.apis.io/carbon-direct/conformance/carbon-direct-conformance.yml
  title: ''
  type: Conformance
  url: conformance/carbon-direct-conformance.yml
- group: other
  href: https://artifacts.apis.io/carbon-direct/hosts/carbon-direct-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/carbon-direct-hosts.yml
- group: other
  href: https://artifacts.apis.io/carbon-direct/vendors/carbon-direct-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/carbon-direct-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.carbon-direct.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.carbon-direct.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://relae.co/about/press
- group: auth
  href: https://artifacts.apis.io/carbon-direct/security/carbon-direct-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/carbon-direct-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/carbon-direct
- group: company
  title: ''
  type: Website
  url: https://relae.co
- group: commercial
  href: https://artifacts.apis.io/carbon-direct/plans/carbon-direct-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/carbon-direct-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/carbon-direct/rate-limits/carbon-direct-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/carbon-direct-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/carbon-direct/finops/carbon-direct-finops.yml
  title: ''
  type: FinOps
  url: finops/carbon-direct-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://www.carbon-direct.com/insights
- group: other
  title: ''
  type: Sustainability
  url: https://www.carbon-direct.com/company
- group: other
  title: ''
  type: Sustainability
  url: https://www.carbon-direct.com/insights/carbon-direct-acquires-pachama
- group: other
  title: ''
  type: Sustainability
  url: https://www.carbon-direct.com/solutions/report
coverage:
  checked: '2026-12-21'
  detail: Carbon Direct provides consulting services and does not expose a public API.
  evidence:
  - status: 200
    url: https://www.carbon-direct.com
  reason: not-a-software-company
  state: none
created: '2026-06-20'
description: Carbon Direct is a science-first carbon management company that pairs an enterprise carbon management platform with a team of 70+ scientists. The platform helps organizations measure emissions, set science-based targets, reduce, and procure high-quality carbon dioxide removal (CDR), with monitoring, reporting, and verification (MRV) capabilities expanded through its 2025 acquisition of Pachama. Carbon Direct is an enterprise SaaS and advisory offering and does not publish a public developer API as of this profile.
finops:
- has_sources: true
  method: generated
  name: Carbon Direct Finops
  primary_unit: ''
  service_category: Carbon Management and Sustainability
  slug: carbon-direct-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/carbon-direct.png
layout: provider
modified: '2026-07-25'
name: Carbon Direct
nav: Providers
network: true
overview: 'Carbon Direct publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network. Tagged areas include Carbon Management, Carbon Removal, CDR, MRV, and Climate.


  Carbon Direct''s developer surface includes engineering blog and 15 more developer resources.'
plans:
- name: Carbon Direct Plans Pricing
  plan_count: 1
  slug: carbon-direct-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 0
  name: Carbon Direct Rate Limits
  slug: carbon-direct-rate-limits
score:
  band: minimal
  composite: 8.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.32
      facet: regulatory
      mean: 20.4
      score: 11.6
      weight: 0.15
    base: 10.26
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.94
  coverage:
    artifact_dirs: 18
    catalog_earned: 29.0
    catalog_earned_first_party: 0.0
    catalog_gap: 86.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 5.5
  facets:
    access_clarity: 21.3
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 50.0
    operational_transparency: 0.0
  previous_composite: 3.4
  provenance:
    conformance: derived
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 11.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
screenshot: https://apis.io/screenshots/carbon-direct/carbon-direct-2026-06-20T173954.png
security:
- kind: domain-security
  name: Carbon Direct Domain Security
  slug: carbon-direct-domain-security
  summary_line: TLSv1.3 · DMARC
slug: carbon-direct
tags:
- Carbon Management
- Carbon Removal
- CDR
- MRV
- Climate
- Sustainability
website: https://relae.co
---
