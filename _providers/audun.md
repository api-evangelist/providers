---
access_model:
  confidence: high
  gated: none
  gated_source:
  - onboarding
  label: Free · Self-serve signup
  onboarding: self-serve
  pricing: free
  public: false
  source:
  - plans
  - authentication
  - scopes
  - security
  trial: false
  try_now: true
agent_readiness:
  band: agent-aware
  dimensions:
    agent_card: false
    agent_skills: false
    agentic_access: false
    agentic_commerce: false
    auth_clarity: bearer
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 6.0
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: The Claims API lets creditors send debt collection claims to Audun straight from their own system, one claim or a thousand at a time, and returns status on the same reference (audun.co homepage). Audu
  name: Audun Claims API
  slug: claims-api
- description: 'Audun''s homepage says it "has an MCP server", so the assistant a creditor already uses can create claims, list them and read their status from the conversation. The endpoint URL and tool list are not '
  name: Audun MCP Server
  slug: mcp-server
artifact_total: 7
common:
- group: build
  href: https://artifacts.apis.io/audun/integrations/audun-integration-edges.yml
  title: ''
  type: IntegrationEdges
  url: integrations/audun-integration-edges.yml
- group: commercial
  href: https://artifacts.apis.io/audun/plans/audun-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/audun-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/audun/authentication/audun-authentication.yml
  title: ''
  type: Authentication
  url: authentication/audun-authentication.yml
- group: auth
  href: https://artifacts.apis.io/audun/scopes/audun-scopes.yml
  title: ''
  type: OAuthScopes
  url: scopes/audun-scopes.yml
- group: agent
  href: https://artifacts.apis.io/audun/llms/audun-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/audun-llms.txt
- group: other
  href: https://artifacts.apis.io/audun/hosts/audun-hosts.yml
  title: ''
  type: Hosts
  url: hosts/audun-hosts.yml
- group: other
  href: https://artifacts.apis.io/audun/vendors/audun-vendors.yml
  title: ''
  type: Vendors
  url: vendors/audun-vendors.yml
- group: auth
  href: https://artifacts.apis.io/audun/security/audun-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/audun-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://audun.co
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://audun.co/no/personvern/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://audun.co/no/vilkar/
coverage:
  checked: '2026-12-09'
  detail: Audun's homepage advertises a Claims API and an MCP server, and its FAQ confirms "a simple API", but the reference and Sandbox are only under "Developers" inside the logged-in business portal (portal.audun.app). Every path under audun.app/api/ answers 401 missing_authorization_header, including a nonsense control path, so no contract is publicly readable.
  evidence:
  - status: 200
    url: https://audun.co
  - status: 200
    url: https://audun.co/no/faq/?lang=en
  - status: 200
    url: https://portal.audun.app/
  - status: 401
    url: https://audun.app/api/openapi.json
  - status: 401
    url: https://audun.app/api/zz-control-nonexistent
  - status: 200
    url: https://audun.app/.well-known/oauth-authorization-server
  reason: customer-only-docs
  state: gated
created: '2026-12-09'
description: Audun is an Oslo, Norway based, AI-native debt collection company (Y Combinator Summer 2026) whose software agents automate the collections process end to end, handling debtor communication and case management for creditors. It operates as a licensed Norwegian debt collection agency, and its website is published primarily in Norwegian. It does not publicly document an API.
image: https://bookface-images.s3.amazonaws.com/small_logos/e7da249d05c3b78e6493d6546cc70a78c450280f.png
layout: provider
modified: '2026-12-09'
name: Audun
nav: Providers
network: true
overview: 'Audun is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Debt Collection, Fintech, Finance, and Artificial Intelligence.


  Audun''s developer surface includes authentication and 10 more developer resources.'
plans:
- name: Audun Plans Pricing
  plan_count: 1
  slug: audun-plans-pricing
random_paper: 21
rate_limits:
- limit_count: 0
  name: Audun Rate Limits
  slug: audun-rate-limits
scopes:
- name: Audun Scopes
  scope_count: 2
  slug: audun-scopes
  summary_line: 2 scopes
score:
  band: emerging
  composite: 20.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.23
      facet: regulatory
      mean: 15.1
      score: 23.3
      weight: 0.15
    base: 19.27
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 20.5
  coverage:
    artifact_dirs: 13
    catalog_earned: 40.0
    catalog_earned_first_party: 8.0
    catalog_gap: 75.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 30.2
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 23.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: Audun Authentication
  slug: audun-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: Audun Domain Security
  slug: audun-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: audun
tags:
- Company
- Debt Collection
- Fintech
- Finance
- Artificial Intelligence
- AI Agents
- Norway
website: https://audun.co
---
