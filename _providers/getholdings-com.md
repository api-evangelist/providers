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
- description: Public API not documented; no machine‑readable contract discovered.
  name: Holdings API
  slug: holdings-api
artifact_total: 4
common:
- group: commercial
  href: https://artifacts.apis.io/getholdings-com/plans/getholdings-com-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/getholdings-com-plans-pricing.yml
- group: auth
  title: ''
  type: Compliance
  url: https://getholdings.com/security
- group: agent
  href: https://artifacts.apis.io/getholdings-com/llms/getholdings-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/getholdings-com-llms.txt
- group: other
  href: https://artifacts.apis.io/getholdings-com/hosts/getholdings-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/getholdings-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/getholdings-com/vendors/getholdings-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/getholdings-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://getholdings.com/terms
- group: operate
  title: ''
  type: Support
  url: https://getholdings.com/help-center
- group: auth
  title: ''
  type: Security
  url: https://getholdings.com/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://getholdings.com/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://getholdings.com/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://getholdings.com/press
- group: company
  title: ''
  type: Blog
  url: https://getholdings.com/resources/blog
- group: auth
  href: https://artifacts.apis.io/getholdings-com/security/getholdings-com-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/getholdings-com-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/getholdings-com/security/getholdings-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/getholdings-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://getholdings.com/
coverage:
  checked: '2026-11-10'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other contract found on any discovered host.
  evidence:
  - status: 200
    url: https://getholdings.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-09'
description: Holdings is an AI‑native financial platform offering banking, invoicing and accounting in one connected account. It enables agents like Claude, ChatGPT or Cursor to draft, send, chase and reconcile invoices with human approval, provides free invoicing and optional double‑entry accounting from $25/mo, and includes business banking via i3 Bank (FDIC‑insured). The service targets freelancers, agencies, nonprofits and SMBs in the United States, offering 48+ free tools and integrations.
image: https://getholdings.com/og-home.png
layout: provider
modified: '2026-11-09'
name: Holdings
nav: Providers
network: true
overview: 'Holdings is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fintech, Artificial Intelligence, Invoicing, and Banking.


  Holdings'' developer surface includes support, pricing, engineering blog, and 12 more developer resources.'
plans:
- name: Holdings Plans Pricing
  plan_count: 3
  slug: getholdings-com-plans-pricing
random_paper: 20
score:
  band: emerging
  composite: 21.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.78
      facet: regulatory
      mean: 20.4
      score: 15.2
      weight: 0.15
    base: 22.01
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 21.23
  coverage:
    artifact_dirs: 12
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 63.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 66.1
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 21.2
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/getholdings-com/getholdings-com-2026-12-08T212058.png
security:
- kind: domain-security
  name: Holdings Domain Security
  slug: getholdings-com-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Holdings Trust Center
  slug: getholdings-com-trust-center
  summary_line: ISO 27001, PCI DSS
slug: getholdings-com
tags:
- Company
- Fintech
- Artificial Intelligence
- Invoicing
- Banking
website: https://getholdings.com/
---
