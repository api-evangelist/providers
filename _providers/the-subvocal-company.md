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
  href: https://artifacts.apis.io/the-subvocal-company/llms/the-subvocal-company-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/the-subvocal-company-llms.txt
- group: other
  href: https://artifacts.apis.io/the-subvocal-company/hosts/the-subvocal-company-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/the-subvocal-company-hosts.yml
- group: other
  href: https://artifacts.apis.io/the-subvocal-company/vendors/the-subvocal-company-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/the-subvocal-company-vendors.yml
- group: auth
  href: https://artifacts.apis.io/the-subvocal-company/security/the-subvocal-company-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/the-subvocal-company-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://subvocal.company
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://subvocal.company/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://subvocal.company/preorder-terms
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://subvocal.company/privacy
coverage:
  checked: '2026-12-24'
  detail: subvocal.company is a pre-launch preorder site for RF-sensing silent speech glasses (five pages per its sitemap, plus an llms.txt) with no developer docs, API host or SDK; api.subvocal.company and docs.subvocal.company do not resolve.
  evidence:
  - status: 200
    url: https://subvocal.company/
  - status: 200
    url: https://subvocal.company/sitemap.xml
  - status: 200
    url: https://subvocal.company/llms.txt
  reason: no-developer-program
  state: none
created: '2026-12-24'
description: The Subvocal Company (The Subvocal Company Inc., San Francisco; Y Combinator Fall 2026) builds Subvocal, silent speech glasses that use radio-frequency sensing to pick up small facial movements as a wearer silently mouths words, and decode them into text on a computer for writing, messaging and using AI without speaking aloud. The product is in development and sold by refundable preorder; the company publishes no public API, developer documentation or SDK.
image: https://subvocal.company/brand/experimental/favicons/apple-touch-icon.png
layout: provider
modified: '2026-12-24'
name: The Subvocal Company
nav: Providers
network: true
overview: The Subvocal Company is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Hardware, Wearables, Silent Speech, and Speech Recognition.
plans:
- name: The Subvocal Company Plans Pricing
  plan_count: 0
  slug: the-subvocal-company-plans-pricing
random_paper: 33
score:
  band: minimal
  composite: 8.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.1
      facet: regulatory
      mean: 15.1
      score: 14.4
      weight: 0.15
    base: 8.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.84
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 14.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: The Subvocal Company Domain Security
  slug: the-subvocal-company-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC
slug: the-subvocal-company
tags:
- Company
- Hardware
- Wearables
- Silent Speech
- Speech Recognition
- Human-Computer Interaction
- Y Combinator
website: https://subvocal.company
---
