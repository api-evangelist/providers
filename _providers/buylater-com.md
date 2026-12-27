---
access_model:
  confidence: low
  gated: none
  gated_source:
  - onboarding
  label: Self-serve signup
  onboarding: self-serve
  pricing: unknown
  public: false
  source:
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
    mcp_registry_listing: hosted
    mcp_server: documented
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
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 20.4
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: BuyLater provides an MCP server for AI assistants to save and list products. Documentation is at https://buylater.com/docs. No public OpenAPI spec is available.
  name: BuyLater API
  slug: buylater-api
artifact_total: 4
common:
- group: auth
  href: https://artifacts.apis.io/buylater-com/authentication/buylater-com-authentication.yml
  title: ''
  type: Authentication
  url: authentication/buylater-com-authentication.yml
- group: agent
  href: https://artifacts.apis.io/buylater-com/mcp/buylater-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/buylater-com-mcp.yml
- group: agent
  href: https://artifacts.apis.io/buylater-com/well-known/buylater-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/buylater-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/buylater-com/hosts/buylater-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/buylater-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/buylater-com/vendors/buylater-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/buylater-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://buylater.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://buylater.com/privacy
- group: docs
  title: ''
  type: Documentation
  url: https://buylater.com/docs
- group: auth
  href: https://artifacts.apis.io/buylater-com/security/buylater-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/buylater-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://buylater.com/
- group: commercial
  href: https://artifacts.apis.io/buylater-com/terms/buylater-com-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/buylater-com-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/buylater-com/privacy/buylater-com-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/buylater-com-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/buylater-com/eligibility/buylater-com-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/buylater-com-eligibility.yml
coverage:
  checked: '2026-11-03'
  detail: Docs page renders via JavaScript and provides no machine‑readable OpenAPI spec.
  evidence:
  - status: 200
    url: https://buylater.com/docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-03'
description: BuyLater is a service that lets users save products they intend to purchase later, providing notifications when items are back in stock, price drops, or new models release. It offers an MCP server for AI assistants like Claude and ChatGPT to interact, using OAuth 2.1 via Clerk for password‑less sign‑in. The platform is currently in beta, with email support via hello@buylater.com.
image: https://buylater.com/opengraph-image?5302567b386c0d21
layout: provider
mcp_servers:
- description: Remote MCP server at buylater.com requiring OAuth.
  name: BuyLater MCP Server
  slug: buylater-com-mcp-yml
modified: '2026-11-03'
name: BuyLater
nav: Providers
network: true
overview: 'BuyLater is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include E-Commerce, Notification, AI Assistant, MCP, and Shopping.


  BuyLater''s developer surface includes authentication, documentation, and 11 more developer resources.'
random_paper: 36
score:
  band: emerging
  composite: 15.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.4
      facet: regulatory
      mean: 17.9
      score: 15.2
      weight: 0.15
    base: 15.72
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 15.32
  coverage:
    artifact_dirs: 11
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 60.0
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 15.3
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: residual_tags
    regime: AI & Biometrics
    regime_id: ai_biometrics
    score: 15.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: BuyLater Authentication
  slug: buylater-com-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: BuyLater Domain Security
  slug: buylater-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: buylater-com
tags:
- E-Commerce
- Notification
- AI Assistant
- MCP
- Shopping
website: https://buylater.com/
---
