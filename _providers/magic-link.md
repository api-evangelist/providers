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
    agent_skills: false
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
    mcp_server: platform
    mcp_tool_quality: na
    model_metadata: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: distinct
    oss_agent_tooling: na
    oss_license_coverage: na
    pagination_ratio: na
    per_operation_cost_declared: na
    protected_resource_metadata: false
    rate_limit_signal: derived
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: true
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 21.3
  scored_at: '2026-12-26'
agentic_access:
- acting_count: 1
  human_in_the_loop: 0
  name: Magic Agentic Access
  operation_count: 3
  slug: magic-link-agentic-access
  summary_line: 3 operations · 1 acting
api_count: 1
apis:
- description: 'REST API for backend integrations: validate Magic-issued DID tokens, fetch user metadata, log out users, and manage white-label policies.'
  name: Magic Admin API
  slug: admin-api
- description: REST API to provision server-managed wallets and sign transactions in backend services.
  name: Magic Server Wallets API
  slug: server-wallets
- baseURL: https://api.magic.link
  baseurl_source: declared
  description: SDK client configuration
  name: Magic Client API
  slug: magic-link-client-api
- baseURL: https://api.magic.link
  baseurl_source: declared
  description: Magic user metadata and session management
  name: Magic Users API
  slug: magic-link-users-api
artifact_total: 15
collections:
- collection_type: open
  name: Magic Admin Client API
  slug: open-magic-link-client-api
- collection_type: open
  name: Magic Admin Client Users API
  slug: open-magic-link-users-api
- collection_type: open
  name: Magic Admin API
  slug: open-magic-link
common:
- group: other
  href: https://artifacts.apis.io/magic-link/capabilities/magic-link-capability-edges.yml
  title: Magic Business Capability Map
  type: CapabilityMap
  url: capabilities/magic-link-capability-edges.yml
- group: agent
  href: https://artifacts.apis.io/magic-link/agentic-access/magic-link-agentic-access.yml
  title: ''
  type: AgenticAccess
  url: agentic-access/magic-link-agentic-access.yml
- group: auth
  href: https://artifacts.apis.io/magic-link/security/magic-link-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/magic-link-domain-security.yml
- group: auth
  href: https://artifacts.apis.io/magic-link/authentication/magic-link-authentication.yml
  title: ''
  type: Authentication
  url: authentication/magic-link-authentication.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/magiclabs-inc
- group: company
  title: ''
  type: Website
  url: https://magic.link/
- group: commercial
  href: https://artifacts.apis.io/magic-link/plans/magic-link-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/magic-link-plans-pricing.yml
- group: operate
  href: https://artifacts.apis.io/magic-link/rate-limits/magic-link-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/magic-link-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/magic-link/finops/magic-link-finops.yml
  title: ''
  type: FinOps
  url: finops/magic-link-finops.yml
- group: company
  title: ''
  type: Blog
  url: https://medium.com/feed/magiclabs
created: '2026-05-08'
description: Magic is an embedded-wallet and authentication platform offering passwordless login (magic links, OAuth, WebAuthn, SMS) plus white-label Embedded Wallets and Server Wallets. Primary surface is the Magic SDK; an Admin REST API exists for user lookup, token validation, and metadata.
finops:
- has_sources: true
  method: generated
  name: Magic Finops
  primary_unit: ''
  service_category: Web3
  slug: magic-link-finops
  template: false
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/magic-link.png
layout: provider
mcp_servers:
- description: Remote MCP server at docs.magic.link over HTTP; 3 tools listed.
  name: Magic MCP Server
  slug: magic-link
modified: '2026-05-08'
name: Magic
nav: Providers
network: true
overview: 'Magic publishes 1 API contract, indexed on the [APIs.io](https://apis.io/) network as 4 APIs, including Client API, Users API, and 2 more. Tagged areas include Web3, Wallets, Authentication, Embedded Wallets, and MPC.


  The Magic catalog on APIs.io includes 1 Spectral governance ruleset.


  Magic''s developer surface includes authentication, engineering blog, and 8 more developer resources.'
plans:
- name: Magic Plans Pricing
  plan_count: 4
  slug: magic-link-plans-pricing
random_paper: 28
rate_limits:
- limit_count: 1
  name: Magic Rate Limits
  slug: magic-link-rate-limits
rules:
- authorship: generated
  effective_rule_count: 91
  extends:
  - spectral:oas
  name: Magic API Rules
  rule_count: 50
  severity_counts:
    error: 48
    hint: 0
    info: 1
    warn: 1
  slug: magic-link-rules
score:
  band: emerging
  composite: 12.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.86
      facet: regulatory
      mean: 19.5
      score: 7.1
      weight: 0.15
    - against: peer mean
      contribution: -0.71
      facet: upsert
      mean: 7.06
      score: 0.0
      weight: 0.1
    base: 15.03
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 12.46
  coverage:
    artifact_dirs: 17
    catalog_earned: 46.5
    catalog_earned_first_party: 0.0
    catalog_gap: 68.5
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 6.4
    contract_governance: 13.6
    contract_quality: 0.0
    developer_ergonomics: 23.3
    discoverability: 68.3
    operational_transparency: 4.8
  previous_composite: 12.5
  provenance:
    agentic_access: derived
    contracts:
      callable: 100.0
      derived: 0
      marker_coverage: 0.0
      total: 2
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 7.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: true
    score: 0.0
screenshot: https://apis.io/screenshots/magic-link/magic-link-2026-10-11T191210.png
security:
- kind: authentication
  name: Magic Authentication
  slug: magic-link-authentication
  summary_line: apiKey · 1 scheme
- kind: domain-security
  name: Magic Domain Security
  slug: magic-link-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: magic-link
tags:
- Web3
- Wallets
- Authentication
- Embedded Wallets
- MPC
website: https://magic.link/
---
