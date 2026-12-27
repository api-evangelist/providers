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
- description: API documentation is provided on the Resources page, but no machine‑readable OpenAPI/GraphQL/AsyncAPI contract was found.
  name: Sickle API
  slug: sickle-api
artifact_total: 3
common:
- group: commercial
  href: https://artifacts.apis.io/sickle-app/plans/sickle-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/sickle-app-plans-pricing.yml
- group: other
  href: https://artifacts.apis.io/sickle-app/hosts/sickle-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/sickle-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/sickle-app/vendors/sickle-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/sickle-app-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://sickle.app/terms-of-services
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://sickle.app/privacy-policy
- group: commercial
  title: ''
  type: Pricing
  url: https://sickle.app/pricing
- group: company
  title: ''
  type: Newsroom
  url: https://sickle.app/press
- group: company
  title: ''
  type: Blog
  url: https://sickle.app/blog
- group: auth
  href: https://artifacts.apis.io/sickle-app/security/sickle-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/sickle-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://sickle.app/
coverage:
  checked: '2026-11-24'
  detail: The provider's documentation pages are rendered via JavaScript, preventing automated extraction of a machine‑readable contract.
  evidence:
  - status: 200
    url: https://sickle.app/resources
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-24'
description: Sickle is a native macOS mail client that consolidates multiple email accounts—including Gmail, Outlook, iCloud, Fastmail, and any IMAP server—into a single interface. It offers features such as colour‑coded mailboxes, an email cleaner, and an integrated MCP server that enables AI agents to interact with your mailboxes. The application focuses on a clean user experience while providing powerful tools for managing and automating email workflows across diverse providers.
image: https://sickle.app/og-image-v2.jpg
layout: provider
modified: '2026-11-24'
name: Sickle
nav: Providers
network: true
overview: 'Sickle is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Email, macOS, Mail Client, Productivity, and AI Integration.


  Sickle''s developer surface includes pricing, engineering blog, and 8 more developer resources.'
plans:
- name: Sickle Plans Pricing
  plan_count: 2
  slug: sickle-app-plans-pricing
random_paper: 1
score:
  band: emerging
  composite: 13.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 14.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.88
  coverage:
    artifact_dirs: 10
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 42.6
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 58.9
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.9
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
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Sickle Domain Security
  slug: sickle-app-domain-security
  summary_line: TLSv1.3 · DMARC
slug: sickle-app
tags:
- Email
- macOS
- Mail Client
- Productivity
- AI Integration
website: https://sickle.app/
---
