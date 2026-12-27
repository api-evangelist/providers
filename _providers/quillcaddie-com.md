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
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 14.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API for QuillCaddie AI-powered capture workspace
  name: QuillCaddie API
  slug: quillcaddie-api
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/quillcaddie-com/plans/quillcaddie-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/quillcaddie-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/quillcaddie-com/llms/quillcaddie-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/quillcaddie-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/quillcaddie-com/well-known/quillcaddie-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/quillcaddie-com-security.txt
- group: auth
  href: https://artifacts.apis.io/quillcaddie-com/well-known/quillcaddie-com-quillcaddie-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/quillcaddie-com-quillcaddie-security.txt
- group: agent
  href: https://artifacts.apis.io/quillcaddie-com/well-known/quillcaddie-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/quillcaddie-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/quillcaddie-com/hosts/quillcaddie-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/quillcaddie-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/quillcaddie-com/vendors/quillcaddie-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/quillcaddie-com-vendors.yml
- group: auth
  title: ''
  type: Security
  url: https://www.quillcaddie.com/legal/business/security
- group: start
  title: ''
  type: Login
  url: https://www.quillcaddie.com/auth/login
- group: auth
  href: https://artifacts.apis.io/quillcaddie-com/security/quillcaddie-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/quillcaddie-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/quillcaddie-com/security/quillcaddie-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/quillcaddie-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/quillcaddie-com/security/quillcaddie-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/quillcaddie-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.quillcaddie.com/
- group: docs
  title: ''
  type: Documentation
  url: https://www.quillcaddie.com/docs
- group: commercial
  title: ''
  type: Pricing
  url: https://www.quillcaddie.com/pricing
- group: operate
  title: ''
  type: Support
  url: https://www.quillcaddie.com/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.quillcaddie.com/legal/consumer/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.quillcaddie.com/legal/privacy
coverage:
  checked: '2026-11-22'
  detail: The QuillCaddie documentation is public but provides no machine‑readable OpenAPI, GraphQL, AsyncAPI, or other contract.
  evidence:
  - status: 200
    url: https://www.quillcaddie.com/docs
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-22'
description: QuillCaddie provides an AI-powered capture workspace designed for builders and developers. It enables users to quickly record raw ideas, voice notes, text, links, images, and screenshots, preserving source material and transforming it into structured outputs such as specs, prompts, plans, and issue drafts. The platform offers features like automatic shape selection, export to markdown or GitHub issues, and integration with AI models, aiming to streamline the workflow from idea capture to actionable deliverables.
image: https://www.quillcaddie.com/brand/quillcaddie-social-preview.png
layout: provider
modified: '2026-11-22'
name: QuillCaddie
nav: Providers
network: true
overview: 'QuillCaddie is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, Workspace, Capture, Builder, and Developers.


  QuillCaddie''s developer surface includes documentation, pricing, support, and 15 more developer resources.'
plans:
- name: QuillCaddie Plans Pricing
  plan_count: 4
  slug: quillcaddie-com-plans-pricing
random_paper: 37
score:
  band: thin
  composite: 27.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 2.52
      facet: regulatory
      mean: 15.1
      score: 31.9
      weight: 0.15
    base: 25.16
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 27.68
  coverage:
    artifact_dirs: 10
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 68.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 75.0
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 27.7
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 31.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: QuillCaddie Domain Security
  slug: quillcaddie-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: QuillCaddie Vulnerability Disclosure
  slug: quillcaddie-com-vulnerability-disclosure
  summary_line: security.txt · contact published
- kind: trust-center
  name: QuillCaddie Trust Center
  slug: quillcaddie-com-trust-center
  summary_line: trust center published
slug: quillcaddie-com
tags:
- Artificial Intelligence
- Workspace
- Capture
- Builder
- Developers
website: https://www.quillcaddie.com/
---
