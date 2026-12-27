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
    agentic_access: derived
    agentic_commerce: false
    auth_clarity: false
    cli: na
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: derived
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_registry_listing: na
    mcp_server: false
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: mostly
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: documented
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 17.5
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 47
  human_in_the_loop: 2
  name: TempMailboxes Agentic Access
  operation_count: 94
  slug: tempmailboxes-agentic-access
  summary_line: 94 operations · 47 acting · 2 human-in-the-loop
api_count: 1
apis:
- description: Public API for temporary email service providing message retrieval and mailbox management.
  name: TempMailboxes API
  slug: tempmailboxes-api
- description: The Abuse API from TempMailboxes, for abuse.
  name: TempMailboxes Abuse API
  slug: tempmailboxes-abuse-api
- description: The Abuse Reports API from TempMailboxes, for abuse reports.
  name: TempMailboxes Abuse Reports API
  slug: tempmailboxes-abuse-reports-api
- description: The Account API from TempMailboxes, for account.
  name: TempMailboxes Account API
  slug: tempmailboxes-account-api
- description: The Admin API from TempMailboxes, for admin.
  name: TempMailboxes Admin API
  slug: tempmailboxes-admin-api
- description: The Auth API from TempMailboxes, for auth.
  name: TempMailboxes Auth API
  slug: tempmailboxes-auth-api
- description: The Domains API from TempMailboxes, for domains.
  name: TempMailboxes Domains API
  slug: tempmailboxes-domains-api
- description: The Health API from TempMailboxes, for health.
  name: TempMailboxes Health API
  slug: tempmailboxes-health-api
- description: The Inboxes API from TempMailboxes, for inboxes.
  name: TempMailboxes Inboxes API
  slug: tempmailboxes-inboxes-api
- description: The Me API from TempMailboxes, for me.
  name: TempMailboxes Me API
  slug: tempmailboxes-me-api
- description: The Plans API from TempMailboxes, for plans.
  name: TempMailboxes Plans API
  slug: tempmailboxes-plans-api
- description: The Ready API from TempMailboxes, for ready.
  name: TempMailboxes Ready API
  slug: tempmailboxes-ready-api
- description: The Webhooks API from TempMailboxes, for webhooks.
  name: TempMailboxes Webhooks API
  slug: tempmailboxes-webhooks-api
artifact_total: 16
common:
- group: agent
  href: https://artifacts.apis.io/tempmailboxes/agentic-access/tempmailboxes-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/tempmailboxes-agentic-access.yml
- group: design
  href: https://artifacts.apis.io/tempmailboxes/rules/tempmailboxes-rules.yml
  title: ''
  type: Spectral
  url: rules/tempmailboxes-rules.yml
- group: design
  href: https://artifacts.apis.io/tempmailboxes/errors/tempmailboxes-problem-types.yml
  title: ''
  type: ErrorCatalog
  url: errors/tempmailboxes-problem-types.yml
- group: design
  href: https://artifacts.apis.io/tempmailboxes/conformance/tempmailboxes-conformance.yml
  title: ''
  type: Conformance
  url: conformance/tempmailboxes-conformance.yml
- group: other
  href: https://artifacts.apis.io/tempmailboxes/hosts/tempmailboxes-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tempmailboxes-hosts.yml
- group: other
  href: https://artifacts.apis.io/tempmailboxes/vendors/tempmailboxes-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tempmailboxes-vendors.yml
- group: auth
  href: https://artifacts.apis.io/tempmailboxes/security/tempmailboxes-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tempmailboxes-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://tempmailboxes.com/
- group: start
  title: ''
  type: DeveloperPortal
  url: https://tempmailboxes.com/developers
- group: docs
  title: ''
  type: APIReference
  url: https://tempmailboxes.com/api/docs/json
- group: start
  title: ''
  type: GettingStarted
  url: https://tempmailboxes.com/developers#getting-started
- group: operate
  title: ''
  type: Support
  url: https://tempmailboxes.com/contact
- group: commercial
  title: ''
  type: Pricing
  url: https://tempmailboxes.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://tempmailboxes.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://tempmailboxes.com/privacy
created: '2026-12-14'
description: TempMailboxes provides a temporary email service that allows users to receive signup emails and verification codes without exposing their personal address. It offers both free public mailboxes that are shared and paid private mailboxes with custom domains and longer retention. Features include API access for developers, OTP event streams, webhook support, and MCP for AI agents. The platform emphasizes clear boundaries between public and private mailboxes, with detailed privacy policies and terms of service.
layout: provider
modified: '2026-12-14'
name: TempMailboxes
nav: Providers
network: true
overview: 'TempMailboxes publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 13 APIs, including Abuse API, Abuse Reports API, Account API, and 10 more. Tagged areas include Company, Email, and Privacy.


  The TempMailboxes catalog on APIs.io includes 1 Spectral governance ruleset.


  TempMailboxes'' developer surface includes API reference, getting-started guide, support, pricing, and 11 more developer resources.'
random_paper: 2
rules:
- authorship: generated
  effective_rule_count: 69
  extends:
  - spectral:oas
  name: TempMailboxes API Rules
  rule_count: 28
  severity_counts:
    error: 24
    hint: 0
    info: 3
    warn: 1
  slug: tempmailboxes-rules
score:
  band: emerging
  composite: 25.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.25
      facet: regulatory
      mean: 15.1
      score: 13.4
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 26.56
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 25.6
  coverage:
    artifact_dirs: 12
    catalog_earned: 29.5
    catalog_earned_first_party: 0.0
    catalog_gap: 85.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 18.2
    contract_quality: 33.2
    developer_ergonomics: 32.6
    discoverability: 44.6
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 25.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 0.0
      derived: 0
      marker_coverage: 0.0
      total: 12
    mcp: derived
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
security:
- kind: domain-security
  name: TempMailboxes Domain Security
  slug: tempmailboxes-domain-security
  summary_line: TLSv1.3
slug: tempmailboxes
tags:
- Company
- Email
- Privacy
website: https://tempmailboxes.com/
---
