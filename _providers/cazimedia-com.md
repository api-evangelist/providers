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
    mcp_server: verified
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
  score: 8.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/cazimedia-com/mcp/cazimedia-com-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/cazimedia-com-hosted-mcp.yml
- group: other
  href: https://artifacts.apis.io/cazimedia-com/hosts/cazimedia-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/cazimedia-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/cazimedia-com/vendors/cazimedia-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/cazimedia-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/cazimedia-com/security/cazimedia-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/cazimedia-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://cazimedia.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://cazimedia.com/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://cazimedia.com/terms
- group: docs
  title: ''
  type: Documentation
  url: https://cazimedia.com/catalog-sentinel/docs
- group: operate
  title: ''
  type: Support
  url: https://cazimedia.com/#contact
- group: commercial
  href: https://artifacts.apis.io/cazimedia-com/terms/cazimedia-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/cazimedia-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/cazimedia-com/privacy/cazimedia-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/cazimedia-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/cazimedia-com/eligibility/cazimedia-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/cazimedia-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/cazimedia-com/ai-preferences/cazimedia-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/cazimedia-com-ai-preferences.yml
coverage:
  checked: '2026-10-29'
  detail: The website provides no developer program or API documentation.
  evidence:
  - status: 200
    url: https://cazimedia.com/
  reason: no-developer-program
  state: none
created: '2026-10-29'
description: Cazi Media builds premium, edge‑optimized applications, plugins, and integrations that enhance workflow productivity for platforms like monday.com and Shopify. Their suite includes tools such as CountSafe Inventory, Item Move Audit Ledger, and Template Drift Repair, aiming to eliminate manual repetitive tasks and provide tamper‑evident audit trails.
image: https://cazimedia.com/favicon.ico
layout: provider
modified: '2026-10-29'
name: cazimedia-com
nav: Providers
network: true
overview: 'cazimedia-com is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Application, Integration, Productivity, Shopify, and Monday.com.


  cazimedia-com''s developer surface includes documentation, support, and 11 more developer resources.'
random_paper: 19
score:
  band: minimal
  composite: 10.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.21
      facet: regulatory
      mean: 15.1
      score: 7.0
      weight: 0.15
    base: 11.95
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.74
  coverage:
    artifact_dirs: 12
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 21.3
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 58.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 10.7
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 7.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/cazimedia-com/cazimedia-com-2026-11-03T123533.png
security:
- kind: domain-security
  name: cazimedia-com Domain Security
  slug: cazimedia-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: cazimedia-com
tags:
- Application
- Integration
- Productivity
- Shopify
- Monday.com
website: https://cazimedia.com/
---
