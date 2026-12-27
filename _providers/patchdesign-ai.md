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
    agentic_commerce: self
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
  score: 3.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/patchdesign-ai/llms/patchdesign-ai-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/patchdesign-ai-llms.txt
- group: agent
  href: https://artifacts.apis.io/patchdesign-ai/well-known/patchdesign-ai-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/patchdesign-ai-well-known.yml
- group: other
  href: https://artifacts.apis.io/patchdesign-ai/hosts/patchdesign-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/patchdesign-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/patchdesign-ai/vendors/patchdesign-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/patchdesign-ai-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://patchdesign.ai/terms
- group: build
  title: ''
  type: SDKs
  url: https://patchdesign.ai/sdk
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://patchdesign.ai/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://patchdesign.ai/press
- group: company
  title: ''
  type: Blog
  url: https://patchdesign.ai/blog
- group: auth
  href: https://artifacts.apis.io/patchdesign-ai/security/patchdesign-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/patchdesign-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://patchdesign.ai/
- group: docs
  title: ''
  type: Documentation
  url: https://patchdesign.ai/ai-tool
- group: docs
  title: ''
  type: APIReference
  url: https://patchdesign.ai/mcp
- group: commercial
  title: ''
  type: Pricing
  url: https://patchdesign.ai/pricing
- group: operate
  title: ''
  type: Contact
  url: https://patchdesign.ai/contact
created: '2026-11-21'
description: Patch Design AI provides a free AI-powered custom patch design tool for individuals and organizations. Users can generate patch designs instantly, review human‑crafted artwork, and order production‑ready embroidered, PVC, woven, chenille, and other patch types. The service serves youth sports teams, law enforcement, military units, scouting groups, corporate branding, and hobbyists worldwide, offering fast turnaround, free design iterations, and transparent pricing.
image: https://patchdesign.ai/og-home-dad-kid.jpg?v=8
layout: provider
modified: '2026-11-21'
name: Patch Design
nav: Providers
network: true
overview: 'Patch Design is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Custom Patches, Design Tool, and E-Commerce.


  Patch Design''s developer surface includes engineering blog, documentation, API reference, pricing, and 11 more developer resources.'
random_paper: 9
score:
  band: emerging
  composite: 15.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.91
      facet: regulatory
      mean: 15.1
      score: 9.0
      weight: 0.15
    base: 15.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.02
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 25.6
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Patch Design Domain Security
  slug: patchdesign-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: patchdesign-ai
tags:
- Company
- Artificial Intelligence
- Custom Patches
- Design Tool
- E-Commerce
website: https://patchdesign.ai/
---
