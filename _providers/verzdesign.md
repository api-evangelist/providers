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
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: served
    cli: na
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Help knowledge base for Verzdesign services and products.
  name: Verzdesign Help Center
  slug: verzdesign-help-center
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/verzdesign/llms/verzdesign-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/verzdesign-llms.txt
- group: agent
  href: https://artifacts.apis.io/verzdesign/well-known/verzdesign-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/verzdesign-well-known.yml
- group: other
  href: https://artifacts.apis.io/verzdesign/hosts/verzdesign-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/verzdesign-hosts.yml
- group: other
  href: https://artifacts.apis.io/verzdesign/vendors/verzdesign-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/verzdesign-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.verzdesign.com/terms-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.verzdesign.com/privacy
- group: docs
  title: ''
  type: Documentation
  url: https://help.verzdesign.com/
- group: auth
  href: https://artifacts.apis.io/verzdesign/security/verzdesign-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/verzdesign-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://verzdesign.com
- group: company
  title: ''
  type: Blog
  url: https://www.verzdesign.com/blog/
coverage:
  checked: '2026-12-25'
  detail: Help center pages are rendered via JavaScript, preventing machine‑readable spec extraction.
  evidence:
  - status: 200
    url: https://help.verzdesign.com/
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-24'
description: Verzdesign is a Singapore‑based web design and development agency that creates modern, responsive websites for businesses. Their services include website design, UI/UX, custom development, and digital strategy, aiming to boost online presence and drive growth for clients across various industries.
layout: provider
modified: '2026-12-24'
name: Verzdesign
nav: Providers
network: true
overview: 'Verzdesign is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Web Design, Singapore, Agency, Development, and UI/UX.


  Verzdesign''s developer surface includes documentation, engineering blog, and 8 more developer resources.'
random_paper: 9
score:
  band: emerging
  composite: 12.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.18
      facet: regulatory
      mean: 15.1
      score: 16.3
      weight: 0.15
    base: 11.79
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.97
  coverage:
    artifact_dirs: 9
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 60.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 16.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Verzdesign Domain Security
  slug: verzdesign-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: verzdesign
tags:
- Web Design
- Singapore
- Agency
- Development
- UI/UX
website: https://verzdesign.com
---
