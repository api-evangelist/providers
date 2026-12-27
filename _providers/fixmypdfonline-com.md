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
api_count: 1
apis:
- description: MCP JSON-RPC API providing PDF manipulation tools such as get_pdf_info.
  name: FixMyPDF MCP API
  slug: fixmypdf-mcp-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/fixmypdfonline-com/plans/fixmypdfonline-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/fixmypdfonline-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/fixmypdfonline-com/llms/fixmypdfonline-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fixmypdfonline-com-llms.txt
- group: other
  href: https://artifacts.apis.io/fixmypdfonline-com/hosts/fixmypdfonline-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fixmypdfonline-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/fixmypdfonline-com/vendors/fixmypdfonline-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fixmypdfonline-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.fixmypdfonline.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.fixmypdfonline.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.fixmypdfonline.com/pricing
- group: start
  title: ''
  type: Login
  url: https://www.fixmypdfonline.com/login
- group: auth
  href: https://artifacts.apis.io/fixmypdfonline-com/security/fixmypdfonline-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fixmypdfonline-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fixmypdfonline.com/
created: '2026-11-08'
description: FixMyPDF provides an online PDF editing suite that allows users to edit, merge, split, compress, sign, and OCR PDFs directly in the browser without uploading files to a server. The service offers a free tier covering 80% of jobs and a paid plan for higher volume, emphasizing privacy and speed. It supports a range of tools including text editing, image insertion, form filling, and redaction, all while preserving original fonts and layout.
image: https://fixmypdfonline.com/en/opengraph-image?3b5e2423058a9b71
layout: provider
modified: '2026-11-08'
name: FixMyPDF
nav: Providers
network: true
overview: 'FixMyPDF is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include PDF, Editing, Online Tool, Free Tier, and Privacy.


  FixMyPDF''s developer surface includes pricing and 9 more developer resources.'
plans:
- name: FixMyPDF Plans Pricing
  plan_count: 3
  slug: fixmypdfonline-com-plans-pricing
random_paper: 0
score:
  band: emerging
  composite: 18.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 19.66
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.84
  coverage:
    artifact_dirs: 9
    catalog_earned: 49.0
    catalog_earned_first_party: 12.0
    catalog_gap: 66.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 73.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.8
  provenance:
    mcp: derived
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
screenshot: https://apis.io/screenshots/fixmypdfonline-com/fixmypdfonline-com-2026-12-08T205732.png
security:
- kind: domain-security
  name: FixMyPDF Domain Security
  slug: fixmypdfonline-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: fixmypdfonline-com
tags:
- PDF
- Editing
- Online Tool
- Free Tier
- Privacy
website: https://fixmypdfonline.com/
---
