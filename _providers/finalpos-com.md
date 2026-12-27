---
access_model:
  confidence: medium
  label: Paid
  onboarding: unknown
  pricing: paid
  public: false
  source:
  - plans
  - authentication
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
    auth_clarity: bearer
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
  score: 10.9
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 3
common:
- group: agent
  href: https://artifacts.apis.io/finalpos-com/mcp/finalpos-com-hosted-mcp.yml
  title: ''
  type: X-MCPManifest
  url: mcp/finalpos-com-hosted-mcp.yml
- group: commercial
  href: https://artifacts.apis.io/finalpos-com/plans/finalpos-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/finalpos-com-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/finalpos-com/authentication/finalpos-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/finalpos-com-authentication.yml
- group: design
  href: https://artifacts.apis.io/finalpos-com/conformance/finalpos-com-conformance.yml
  title: ''
  type: Conformance
  url: conformance/finalpos-com-conformance.yml
- group: agent
  href: https://artifacts.apis.io/finalpos-com/llms/finalpos-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/finalpos-com-llms.txt
- group: other
  href: https://artifacts.apis.io/finalpos-com/hosts/finalpos-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/finalpos-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/finalpos-com/vendors/finalpos-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/finalpos-com-vendors.yml
- group: operate
  title: ''
  type: ChangeLog
  url: https://finalpos.com/release-notes
- group: auth
  href: https://artifacts.apis.io/finalpos-com/security/finalpos-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/finalpos-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://finalpos.com/
- group: docs
  title: ''
  type: Documentation
  url: https://finalpos.com/docs
- group: company
  title: ''
  type: Blog
  url: https://finalpos.com/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://finalpos.com/pricing
- group: start
  title: ''
  type: GettingStarted
  url: https://finalpos.com/get-started
- group: operate
  title: ''
  type: Support
  url: https://finalpos.com/help
- group: commercial
  title: ''
  type: TermsOfService
  url: https://finalpos.com/legal/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://finalpos.com/legal/privacy
- group: commercial
  href: https://artifacts.apis.io/finalpos-com/terms/finalpos-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/finalpos-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/finalpos-com/privacy/finalpos-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/finalpos-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/finalpos-com/eligibility/finalpos-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/finalpos-com-eligibility.yml
- group: docs
  href: https://artifacts.apis.io/finalpos-com/ai-preferences/finalpos-com-ai-preferences.yml
  title: ''
  type: AIPreferences
  url: ai-preferences/finalpos-com-ai-preferences.yml
- group: commercial
  href: https://artifacts.apis.io/finalpos-com/data-license/finalpos-com-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/finalpos-com-data-license.yml
coverage:
  checked: '2026-10-30'
  detail: Documentation pages are rendered via JavaScript and no machine‑readable OpenAPI spec was found.
  evidence:
  - status: 200
    url: https://finalpos.com/docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-30'
description: Final POS provides customizable point-of-sale systems, kiosks, and mobile checkout solutions for merchants and resellers. Their platform offers a checkout OS, hardware integration, FinAI tools, and APIs for building apps and extensions, aiming to streamline in‑person commerce across various business sizes.
image: https://finalpos.com/opengraph-image
layout: provider
modified: '2026-10-30'
name: finalpos-com
nav: Providers
network: true
overview: 'finalpos-com is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Point-of-Sale, Retail, Payments, and Fintech.


  finalpos-com''s developer surface includes authentication, changelog, documentation, engineering blog, pricing, getting-started guide, support, and 15 more developer resources.'
plans:
- name: finalpos-com Plans Pricing
  plan_count: 4
  slug: finalpos-com-plans-pricing
random_paper: 24
score:
  band: thin
  composite: 31.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.81
      facet: regulatory
      mean: 19.5
      score: 24.9
      weight: 0.15
    base: 30.97
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 31.78
  coverage:
    artifact_dirs: 19
    catalog_earned: 39.0
    catalog_earned_first_party: 12.0
    catalog_gap: 76.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 66.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 39.5
    discoverability: 58.3
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 31.8
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 24.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/finalpos-com/finalpos-com-2026-11-03T132010.png
security:
- kind: authentication
  name: finalpos-com Authentication
  slug: finalpos-com-authentication
  summary_line: 2 schemes
- kind: domain-security
  name: finalpos-com Domain Security
  slug: finalpos-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: finalpos-com
tags:
- Company
- Point-of-Sale
- Retail
- Payments
- Fintech
website: https://finalpos.com/
---
