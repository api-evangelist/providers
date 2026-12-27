---
access_model:
  confidence: low
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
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
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: verified
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: na
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 25.7
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: RemoveZero Agentic Access
  operation_count: 1
  slug: removezero-com-agentic-access
  summary_line: 1 operation · 1 acting
api_count: 1
apis:
- baseURL: https://removezero.com
  baseurl_source: declared
  description: The Remove Background API from RemoveZero, for remove background.
  name: RemoveZero Remove Background API
  slug: removezero-com-remove-background-api
artifact_total: 5
common:
- group: agent
  href: https://artifacts.apis.io/removezero-com/agentic-access/removezero-com-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/removezero-com-agentic-access.yml
- group: commercial
  href: https://artifacts.apis.io/removezero-com/plans/removezero-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/removezero-com-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/removezero-com/rules/removezero-com-rules.yml
  title: ''
  type: Spectral
  url: rules/removezero-com-rules.yml
- group: design
  href: https://artifacts.apis.io/removezero-com/conventions/removezero-com-conventions.yml
  title: ''
  type: Idempotency
  url: conventions/removezero-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/removezero-com/conventions/removezero-com-conventions.yml
  title: ''
  type: Conventions
  url: conventions/removezero-com-conventions.yml
- group: design
  href: https://artifacts.apis.io/removezero-com/conformance/removezero-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/removezero-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/removezero-com/llms/removezero-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/removezero-com-llms.txt
- group: other
  href: https://artifacts.apis.io/removezero-com/hosts/removezero-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/removezero-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/removezero-com/vendors/removezero-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/removezero-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://removezero.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://removezero.com/privacy
- group: start
  title: ''
  type: Login
  url: https://removezero.com/login
- group: commercial
  title: ''
  type: Pricing
  url: https://removezero.com/pricing
- group: auth
  href: https://artifacts.apis.io/removezero-com/security/removezero-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/removezero-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://removezero.com
- group: docs
  title: ''
  type: Documentation
  url: https://removezero.com/api-docs
created: '2026-12-10'
description: RemoveZero provides an AI-powered background removal service that lets users instantly erase backgrounds from images. The platform offers a free tier with 30 high‑resolution images per month and a paid plan starting at $9 for bulk processing of up to 50 images at a time. It supports a unified REST API available in 17 programming languages, detailed documentation, and SDKs for easy integration into web, mobile, and e‑commerce applications. The service is built for developers and designers needing fast, reliable, and scalable image background removal.
image: https://removezero.com/opengraph-image.png
layout: provider
modified: '2026-12-10'
name: RemoveZero
nav: Providers
network: true
overview: 'RemoveZero publishes 1 API contract indexed on the [APIs.io](https://apis.io/) network: Remove Background API. Tagged areas include Company, Artificial Intelligence, Image Processing, and Background Removal.


  The RemoveZero catalog on APIs.io includes 1 Spectral governance ruleset.


  RemoveZero''s developer surface includes pricing, documentation, and 14 more developer resources.'
plans:
- name: RemoveZero Plans Pricing
  plan_count: 4
  slug: removezero-com-plans-pricing
random_paper: 26
rules:
- authorship: generated
  effective_rule_count: 88
  extends:
  - spectral:oas
  name: RemoveZero API Rules
  rule_count: 47
  severity_counts:
    error: 45
    hint: 0
    info: 1
    warn: 1
  slug: removezero-com-rules
score:
  band: thin
  composite: 35.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.12
      facet: regulatory
      mean: 15.1
      score: 14.3
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 36.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 35.81
  coverage:
    artifact_dirs: 14
    catalog_earned: 48.5
    catalog_earned_first_party: 12.0
    catalog_gap: 66.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 55.3
    developer_ergonomics: 9.3
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 35.8
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 1
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: RemoveZero Domain Security
  slug: removezero-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: removezero-com
tags:
- Company
- Artificial Intelligence
- Image Processing
- Background Removal
website: https://removezero.com
---
