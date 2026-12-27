---
access_model:
  confidence: medium
  gated: none
  gated_source:
  - onboarding
  label: Freemium · Self-serve signup
  onboarding: self-serve
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: documented
    agentic_access: derived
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
    mcp_server: documented
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: verified
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: partial
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 26.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Zyntra Agentic Access
  operation_count: 5
  slug: zyntra-app-agentic-access
  summary_line: 5 operations · 1 acting
api_count: 1
apis:
- description: Read‑only email testing API allowing automation of sign‑up, password‑reset, magic‑link and OTP flows.
  name: Zyntra API
  slug: zyntra-api
- baseURL: https://api.zyntra.app
  baseurl_source: declared
  description: The Attachment API from Zyntra, for attachment.
  name: Zyntra Attachment API
  slug: zyntra-app-attachment-api
- baseURL: https://api.zyntra.app
  baseurl_source: declared
  description: The Email API from Zyntra, for email.
  name: Zyntra Email API
  slug: zyntra-app-email-api
artifact_total: 10
common:
- group: commercial
  href: https://artifacts.apis.io/zyntra-app/plans/zyntra-app-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/zyntra-app-plans-pricing.yml
- group: agent
  href: https://artifacts.apis.io/zyntra-app/llms/zyntra-app-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/zyntra-app-llms.txt
- group: agent
  href: https://artifacts.apis.io/zyntra-app/mcp/zyntra-app-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/zyntra-app-mcp.yml
- group: other
  href: https://artifacts.apis.io/zyntra-app/hosts/zyntra-app-hosts.yml
  title: ''
  type: Hosts
  url: hosts/zyntra-app-hosts.yml
- group: other
  href: https://artifacts.apis.io/zyntra-app/vendors/zyntra-app-vendors.yml
  title: ''
  type: Vendors
  url: vendors/zyntra-app-vendors.yml
- group: build
  href: https://artifacts.apis.io/zyntra-app/packages/zyntra-app-packages.yml
  title: ''
  type: SDKs
  url: packages/zyntra-app-packages.yml
- group: build
  href: https://artifacts.apis.io/zyntra-app/packages/zyntra-app-packages.yml
  title: ''
  type: Packages
  url: packages/zyntra-app-packages.yml
- group: auth
  href: https://artifacts.apis.io/zyntra-app/security/zyntra-app-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/zyntra-app-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://zyntra.app/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.zyntra.app
- group: docs
  title: ''
  type: APIReference
  url: https://docs.zyntra.app/api
- group: start
  title: ''
  type: GettingStarted
  url: https://docs.zyntra.app/getting-started
- group: commercial
  title: ''
  type: Pricing
  url: https://zyntra.app/pricing
- group: company
  title: ''
  type: Blog
  url: https://zyntra.app/blog
- group: commercial
  title: ''
  type: TermsOfService
  url: https://zyntra.app/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://zyntra.app/privacy-policy
- group: commercial
  href: https://artifacts.apis.io/zyntra-app/terms/zyntra-app-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/zyntra-app-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/zyntra-app/privacy/zyntra-app-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/zyntra-app-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/zyntra-app/eligibility/zyntra-app-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/zyntra-app-eligibility.yml
coverage:
  checked: '2026-10-31'
  detail: Docs are served as a JavaScript SPA, preventing machine‑readable spec discovery.
  evidence:
  - status: 200
    url: https://docs.zyntra.app
  reason: js-rendered-docs
  state: unreadable
created: '2026-10-31'
description: Zyntra provides a read‑only email testing API that lets developers automate sign‑up, password‑reset, magic‑link and OTP flows. By sending test emails to team‑specific addresses, teams can retrieve email content, links and attachments over a simple REST endpoint. The service includes free tools like SPF/DKIM/DMARC checking, an email header analyzer, and SDKs for popular test frameworks. Plans range from a free tier with 150 emails/month to paid tiers with higher limits and longer retention.
layout: provider
mcp_servers:
- description: Remote MCP server at mcp.zyntra.app requiring an API key.
  name: Zyntra MCP Server
  slug: zyntra-app-mcp-yml
modified: '2026-10-31'
name: Zyntra
nav: Providers
network: true
overview: 'Zyntra publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 3 APIs, including Attachment API, Email API, and 1 more. Tagged areas include Email Testing, Automated Tests, QA, Password Reset, and Magic Link.


  The Zyntra catalog on APIs.io includes 1 Spectral governance ruleset.


  Zyntra''s developer surface includes documentation, API reference, getting-started guide, pricing, engineering blog, and 14 more developer resources.'
plans:
- name: Zyntra Plans Pricing
  plan_count: 3
  slug: zyntra-app-plans-pricing
random_paper: 6
rules:
- authorship: generated
  effective_rule_count: 53
  extends:
  - spectral:oas
  name: Zyntra API Rules
  rule_count: 12
  severity_counts:
    error: 10
    hint: 0
    info: 1
    warn: 1
  slug: zyntra-app-rules
score:
  band: developing
  composite: 39.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 40.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 39.64
  coverage:
    artifact_dirs: 24
    catalog_earned: 46.5
    catalog_earned_first_party: 12.0
    catalog_gap: 68.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 48.7
    developer_ergonomics: 37.2
    discoverability: 63.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 39.6
  provenance:
    agentic_access: derived
    conformance: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: derived
    skills: unknown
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
    note: 'Not scored: this provider''s published contracts declare no write operations, and a read-only API cannot create-or-update. Excluded from the denominator, not zeroed.'
    reason: read_only
security:
- kind: authentication
  name: Zyntra Authentication
  slug: zyntra-app-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Zyntra Domain Security
  slug: zyntra-app-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
skill_count: 1
skills:
- name: email-management
  slug: zyntra-app-email-management
  url: https://artifacts.apis.io/zyntra-app/skills/zyntra-app-email-management.md
slug: zyntra-app
tags:
- Email Testing
- Automated Tests
- QA
- Password Reset
- Magic Link
website: https://zyntra.app/
---
