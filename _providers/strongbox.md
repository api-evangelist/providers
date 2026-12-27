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
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/strongbox/llms/strongbox-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/strongbox-llms.txt
- group: other
  href: https://artifacts.apis.io/strongbox/hosts/strongbox-hosts.yml
  title: ''
  type: Hosts
  url: hosts/strongbox-hosts.yml
- group: other
  href: https://artifacts.apis.io/strongbox/vendors/strongbox-vendors.yml
  title: ''
  type: Vendors
  url: vendors/strongbox-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.crunchafi.com/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://www.crunchafi.com/help-center
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.crunchafi.com/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.crunchafi.com/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://www.crunchafi.com/newsroom
- group: docs
  title: ''
  type: Documentation
  url: https://www.crunchafi.com/resources/guides
- group: company
  title: ''
  type: Blog
  url: https://www.crunchafi.com/blog
- group: auth
  href: https://artifacts.apis.io/strongbox/security/strongbox-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/strongbox-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://strongbox.ai/
coverage:
  checked: '2026-10-21'
  detail: Homepage and developer pages are JavaScript‑rendered with no machine‑readable spec discovered.
  evidence:
  - status: 200
    url: https://www.crunchafi.com
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-21'
description: 'Crunchafi is a company surfaced via the API Evangelist harvest backlog (source: g2-catalog) and added to the network as a stub for full-pipeline profiling.'
layout: provider
modified: '2026-10-21'
name: Crunchafi
nav: Providers
network: true
overview: 'Crunchafi is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Lease Accounting, Data Extraction, Software-as-a-Service, Accounting Software, and CPA Firms.


  Crunchafi''s developer surface includes support, pricing, documentation, engineering blog, and 8 more developer resources.'
plans:
- name: Crunchafi Plans Pricing
  plan_count: 0
  slug: strongbox-plans-pricing
random_paper: 38
score:
  band: emerging
  composite: 12.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 12.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.0
  coverage:
    artifact_dirs: 9
    catalog_earned: 20.0
    catalog_earned_first_party: 0.0
    catalog_gap: 95.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 44.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 12.0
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
screenshot: https://apis.io/screenshots/strongbox/strongbox-2026-11-03T143934.png
security:
- kind: domain-security
  name: Crunchafi Domain Security
  slug: strongbox-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: strongbox
tags:
- Lease Accounting
- Data Extraction
- Software-as-a-Service
- Accounting Software
- CPA Firms
- Financial Professionals
- Compliance
website: https://strongbox.ai/
---
