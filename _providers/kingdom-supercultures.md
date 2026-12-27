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
  href: https://artifacts.apis.io/kingdom-supercultures/llms/kingdom-supercultures-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/kingdom-supercultures-llms.txt
- group: other
  href: https://artifacts.apis.io/kingdom-supercultures/hosts/kingdom-supercultures-hosts.yml
  title: ''
  type: Hosts
  url: hosts/kingdom-supercultures-hosts.yml
- group: other
  href: https://artifacts.apis.io/kingdom-supercultures/vendors/kingdom-supercultures-vendors.yml
  title: ''
  type: Vendors
  url: vendors/kingdom-supercultures-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.kingdomsuperculture.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.kingdomsuperculture.com/legal/privacy
- group: other
  title: ''
  type: Leadership
  url: https://www.kingdomsuperculture.com/team
- group: company
  title: ''
  type: Blog
  url: https://www.kingdomsuperculture.com/blog
- group: auth
  href: https://artifacts.apis.io/kingdom-supercultures/security/kingdom-supercultures-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/kingdom-supercultures-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.kingdomsuperculture.com/
coverage:
  checked: '2026-12-05'
  detail: Kingdom Supercultures provides pet health products and does not offer a software API.
  evidence:
  - status: 200
    url: https://www.kingdomsuperculture.com/
  reason: not-a-software-company
  state: none
created: '2026-12-05'
description: Kingdom Supercultures develops and sells Superculture® ingredients for pet health, leveraging microbiome science to create postbiotic solutions that improve skin, coat, and overall wellbeing in dogs and cats. Their research-backed products aim to reduce itching, enhance stool quality, and support immune health, positioning the company as an innovative leader in pet nutrition and wellness.
layout: provider
modified: '2026-12-05'
name: Kingdom Supercultures
nav: Providers
network: true
overview: 'Kingdom Supercultures is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Pet Health, Biotechnology, Microbiome, and Nutrition.


  Kingdom Supercultures'' developer surface includes engineering blog and 8 more developer resources.'
random_paper: 36
score:
  band: minimal
  composite: 8.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.38
      facet: regulatory
      mean: 12.1
      score: 9.6
      weight: 0.15
    base: 9.22
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.85
  coverage:
    artifact_dirs: 11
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
    developer_ergonomics: 2.3
    discoverability: 53.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 8.8
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/kingdom-supercultures/kingdom-supercultures-2026-12-08T222823.png
security:
- kind: domain-security
  name: Kingdom Supercultures Domain Security
  slug: kingdom-supercultures-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: kingdom-supercultures
tags:
- Company
- Pet Health
- Biotechnology
- Microbiome
- Nutrition
website: https://www.kingdomsuperculture.com/
---
