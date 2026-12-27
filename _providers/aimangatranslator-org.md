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
    well_known_catalog: true
  schema_version: '0.2'
  score: 21.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Remote MCP server providing OCR operations via JSON-RPC. Documentation at /mcp-server.
  name: AIMangaTranslator MCP API
  slug: aimangatranslator-mcp-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/aimangatranslator-org/plans/aimangatranslator-org-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/aimangatranslator-org-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/aimangatranslator-org/llms/aimangatranslator-org-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aimangatranslator-org-llms.txt
- group: agent
  href: https://artifacts.apis.io/aimangatranslator-org/well-known/aimangatranslator-org-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/aimangatranslator-org-well-known.yml
- group: other
  href: https://artifacts.apis.io/aimangatranslator-org/hosts/aimangatranslator-org-hosts.yml
  title: ''
  type: Hosts
  url: hosts/aimangatranslator-org-hosts.yml
- group: other
  href: https://artifacts.apis.io/aimangatranslator-org/vendors/aimangatranslator-org-vendors.yml
  title: ''
  type: Vendors
  url: vendors/aimangatranslator-org-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://aimangatranslator.org/terms-of-service
- group: operate
  title: ''
  type: Support
  url: https://aimangatranslator.org/support
- group: start
  title: ''
  type: SignUp
  url: https://aimangatranslator.org/sign-up?callbackUrl=%2F%23reader
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aimangatranslator.org/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://aimangatranslator.org/pricing
- group: company
  title: ''
  type: Blog
  url: https://aimangatranslator.org/blog
- group: auth
  href: https://artifacts.apis.io/aimangatranslator-org/security/aimangatranslator-org-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aimangatranslator-org-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://aimangatranslator.org
- group: docs
  title: ''
  type: Documentation
  url: https://aimangatranslator.org/mcp-server
coverage:
  detail: the company serves an API surface but requires credentials before any description of it can be read
  evidence:
  - status: 401
    url: https://aimangatranslator.org/mcp
  - status: 200
    url: https://aimangatranslator.org
  reason: partner-login
  state: gated
created: '2026-12-13'
description: AIMangaTranslator provides a Japanese OCR service that runs in the browser, allowing users to upload images, photos, or PDFs and extract editable text. It supports vertical column layouts, furigana annotations, and outputs in TXT or DOCX formats. The platform offers a remote MCP server for API access, secured with OAuth 2.1 and API keys, and includes a setup guide at /mcp-server. The service is aimed at developers needing OCR capabilities for Japanese text processing.
image: https://aimangatranslator.org/og.jpg
layout: provider
modified: '2026-12-13'
name: AIMangaTranslator
nav: Providers
network: true
overview: 'AIMangaTranslator is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include OCR, Japanese, and Translation.


  AIMangaTranslator''s developer surface includes support, signup flow, pricing, engineering blog, documentation, and 9 more developer resources.'
plans:
- name: AIMangaTranslator Plans Pricing
  plan_count: 13
  slug: aimangatranslator-org-plans-pricing
random_paper: 29
score:
  band: emerging
  composite: 22.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.09
      facet: regulatory
      mean: 15.1
      score: 15.7
      weight: 0.15
    base: 22.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 22.12
  coverage:
    artifact_dirs: 10
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 22.1
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 15.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: AIMangaTranslator Domain Security
  slug: aimangatranslator-org-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: aimangatranslator-org
tags:
- OCR
- Japanese
- Translation
website: https://aimangatranslator.org
---
