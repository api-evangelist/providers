---
access_model:
  confidence: low
  label: Enterprise
  onboarding: unknown
  pricing: enterprise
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 2.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 4
common:
- group: operate
  href: https://artifacts.apis.io/truewind/changelog/truewind-changelog.yml
  title: ''
  type: ChangeLog
  url: changelog/truewind-changelog.yml
- group: auth
  title: ''
  type: Compliance
  url: https://truewind.ai/trust-and-security
- group: agent
  href: https://artifacts.apis.io/truewind/llms/truewind-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/truewind-llms.txt
- group: other
  href: https://artifacts.apis.io/truewind/hosts/truewind-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/truewind-hosts.yml
- group: build
  href: https://artifacts.apis.io/truewind/integrations/truewind-integration-edges.yml
  title: ''
  type: X-IntegrationEdges
  url: integrations/truewind-integration-edges.yml
- group: other
  href: https://artifacts.apis.io/truewind/vendors/truewind-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/truewind-vendors.yml
- group: company
  title: ''
  type: Newsroom
  url: https://truewind.ai/press
- group: company
  title: ''
  type: Website
  url: https://truewind.ai
- group: company
  title: ''
  type: Blog
  url: https://truewind.ai/blog
- group: commercial
  title: ''
  type: Pricing
  url: https://truewind.ai/pricing
- group: operate
  title: ''
  type: Support
  url: https://truewind.ai/support
- group: start
  title: ''
  type: Login
  url: https://app.truewind.ai/login/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://truewind.ai/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://truewind.ai/privacy-policy
- group: operate
  title: ''
  type: ChangeLog
  url: https://truewind.ai/support/feature-release-history
- group: other
  title: ''
  type: Subprocessors
  url: https://truewind.ai/trust-and-security/subprocessors
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://truewind.ai/privacy-policy
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/truewindai
- group: company
  title: ''
  type: Twitter
  url: https://x.com/truewindai
- group: learn
  title: ''
  type: YouTube
  url: https://www.youtube.com/@TruewindAccountant
- group: auth
  href: https://artifacts.apis.io/truewind/security/truewind-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/truewind-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/truewind/security/truewind-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/truewind-domain-security.yml
coverage:
  checked: '2026-12-24'
  detail: truewind.ai is a sales site for a hosted AI accounting app whose llms.txt, sitemap and support center list no API, developer docs or MCP server; integrations run outward to Sage Intacct, QuickBooks, NetSuite and other ledgers, and /docs and /api return 404.
  evidence:
  - status: 200
    url: https://truewind.ai/llms.txt
  - status: 200
    url: https://truewind.ai/support
  - status: 404
    url: https://truewind.ai/docs
  - status: 404
    url: https://truewind.ai/api
  reason: no-developer-program
  state: none
created: '2026-12-24'
description: Truewind is an AI-native accounting automation platform (Y Combinator-backed) whose AI agents turn bank statements, payout reports and source files into GL-ready journal entries, reconciliations, workpapers and SOPs. Its Workpaper Agent and close tools work on top of an existing ledger such as Sage Intacct, QuickBooks Online, Intuit Enterprise Suite or NetSuite, with reviewed entries delivered to Workday, Dynamics 365, SAP, Oracle, Blackbaud and MIP. Truewind does not publish a public developer API; customers use the hosted web application.
image: https://truewind.ai/og-truewind-redesign.png
layout: provider
modified: '2026-12-24'
name: Truewind
nav: Providers
network: true
overview: 'Truewind is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Accounting, Artificial Intelligence, Automation, and Finance.


  Truewind''s developer surface includes changelog, engineering blog, pricing, support, YouTube channel, and 17 more developer resources.'
plans:
- name: Truewind Plans Pricing
  plan_count: 0
  slug: truewind-plans-pricing
random_paper: 2
rate_limits:
- limit_count: 0
  name: Truewind Rate Limits
  slug: truewind-rate-limits
score:
  band: emerging
  composite: 19.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.07
      facet: regulatory
      mean: 15.1
      score: 22.2
      weight: 0.15
    base: 18.75
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 19.81
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 48.9
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 57.1
    operational_transparency: 14.3
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 22.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Truewind Domain Security
  slug: truewind-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: trust-center
  name: Truewind Trust Center
  slug: truewind-trust-center
  summary_line: SOC 2
slug: truewind
tags:
- Company
- Accounting
- Artificial Intelligence
- Automation
- Finance
- Reconciliation
- Bookkeeping
website: https://truewind.ai
---
