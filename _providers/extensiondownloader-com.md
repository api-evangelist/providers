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
    consent_identity: signal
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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Chrome Extension Data API providing endpoints for extension data, rankings, reviews and analysis.
  name: Extension Downloader API
  slug: extension-downloader-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/extensiondownloader-com/plans/extensiondownloader-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/extensiondownloader-com-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/extensiondownloader-com/llms/extensiondownloader-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/extensiondownloader-com-llms.txt
- group: other
  href: https://artifacts.apis.io/extensiondownloader-com/hosts/extensiondownloader-com-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/extensiondownloader-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/extensiondownloader-com/vendors/extensiondownloader-com-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/extensiondownloader-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://extensiondownloader.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://extensiondownloader.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://extensiondownloader.com/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://extensiondownloader.com/category/lifestyle/news
- group: company
  title: ''
  type: Blog
  url: https://extensiondownloader.com/blog
- group: start
  title: ''
  type: GettingStarted
  url: https://extensiondownloader.com/mcp
- group: auth
  href: https://artifacts.apis.io/extensiondownloader-com/security/extensiondownloader-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/extensiondownloader-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://extensiondownloader.com
- group: docs
  title: ''
  type: Documentation
  url: https://extensiondownloader.com/developers
coverage:
  checked: '2026-12-19'
  detail: Documentation is publicly readable but provides no machine‑readable OpenAPI, AsyncAPI, GraphQL, gRPC or WSDL contracts.
  evidence:
  - status: 200
    url: https://extensiondownloader.com/developers
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-19'
description: Extension Downloader is an independent third‑party service that helps users discover, download, and research Chrome extensions. It provides CRX and ZIP packages, version histories, source code, permissions, user reviews, and growth‑trend analytics. The platform is not affiliated with Google or the Chrome Web Store, and its data is collected from public store listings and research tools.
image: https://extensiondownloader.com/images/social/extension-downloader-jade-v3.png
layout: provider
modified: '2026-12-19'
name: Extension Downloader
nav: Providers
network: true
overview: 'Extension Downloader is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Chrome, Extensions, Data, Research, and Downloads.


  Extension Downloader''s developer surface includes pricing, engineering blog, getting-started guide, documentation, and 9 more developer resources.'
plans:
- name: Extension Downloader Plans Pricing
  plan_count: 3
  slug: extensiondownloader-com-plans-pricing
random_paper: 24
score:
  band: emerging
  composite: 20.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 21.49
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.5
  coverage:
    artifact_dirs: 9
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 51.1
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 66.1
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
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Extension Downloader Domain Security
  slug: extensiondownloader-com-domain-security
  summary_line: TLSv1.3
slug: extensiondownloader-com
tags:
- Chrome
- Extensions
- Data
- Research
- Downloads
website: https://extensiondownloader.com
---
