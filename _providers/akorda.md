---
access_model:
  confidence: low
  label: Paid
  onboarding: unknown
  pricing: paid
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
artifact_total: 2
common:
- group: auth
  href: https://artifacts.apis.io/akorda/security/akorda-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/akorda-domain-security.yml
- group: commercial
  title: ''
  type: Pricing
  url: https://www.legalsifter.com/solutions/pricing/
- group: commercial
  href: https://artifacts.apis.io/akorda/plans/akorda-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/akorda-plans-pricing.yml
- group: company
  title: ''
  type: Website
  url: https://www.legalsifter.com/
- group: company
  title: ''
  type: Blog
  url: https://www.legalsifter.com/resources?type__in=Blog
- group: operate
  title: ''
  type: Support
  url: https://www.legalsifter.com/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.legalsifter.com/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.legalsifter.com/privacy
- group: other
  href: https://artifacts.apis.io/akorda/privacy/akorda-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/akorda-privacy-policy.yml
created: '2026-07-17'
description: 'Akorda was a contract intelligence and contract lifecycle management (CLM) startup that applied artificial intelligence and natural language processing to accelerate contract negotiation, review, and management for legal and procurement teams. Backed by Bloomberg Beta, the company built machine-learning tooling to surface risky clauses, benchmark contract language against standards, and streamline the redlining and approval workflow. Akorda has since been acquired and absorbed into LegalSifter: its former domain (akorda.com) now redirects to legalsifter.com, and no independent Akorda product, developer portal, or public API remains. This profile is retained as a network lead and reflects the acquisition rather than a live, standalone API provider.'
image: https://www.legalsifter.com/favicon.ico
layout: provider
modified: '2026-07-17'
name: Akorda
nav: Providers
network: true
overview: 'Akorda is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Contract Management, Contract Lifecycle Management, Legal Tech, and Artificial Intelligence.


  Akorda''s developer surface includes pricing, engineering blog, support, and 6 more developer resources.'
plans:
- name: Akorda Plans Pricing
  plan_count: 8
  slug: akorda-plans-pricing
random_paper: 26
score:
  band: emerging
  composite: 16.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 17.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.52
  coverage:
    artifact_dirs: 8
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 55.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 16.5
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/akorda/akorda-2026-07-25T195520.png
security:
- kind: domain-security
  name: Akorda Domain Security
  slug: akorda-domain-security
  summary_line: TLSv1.3 · DMARC
slug: akorda
tags:
- Company
- Contract Management
- Contract Lifecycle Management
- Legal Tech
- Artificial Intelligence
- Natural Language Processing
- Legal AI
- Acquired
website: https://www.legalsifter.com/
---
