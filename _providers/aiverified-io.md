---
access_model:
  confidence: high
  label: Freemium
  onboarding: unknown
  pricing: freemium
  public: false
  source:
  - plans
  - authentication
  - rate-limits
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
    auth_clarity: open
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 13.9
  scored_at: '2026-12-26'
api_count: 2
apis:
- description: 'Public, read-only JSON API that returns the AI Verified record for a business by domain or by its 64-character record ID: status (GOLD_VERIFIED, SILVER_DOMAIN_ATTESTED, BRONZE_PUBLIC_RECORD or NOT_FOU'
  name: AI Verified Verification API
  slug: verification-api
- description: Public, unauthenticated, read-only remote MCP server (streamable HTTP) for looking up AI Verified business identity records by domain or record ID (verify_business) and published city and trade regist
  name: AI Verified MCP Server
  slug: mcp-server
artifact_total: 8
common:
- group: operate
  href: https://artifacts.apis.io/aiverified-io/rate-limits/aiverified-io-rate-limits.yml
  title: ''
  type: RateLimits
  url: rate-limits/aiverified-io-rate-limits.yml
- group: commercial
  href: https://artifacts.apis.io/aiverified-io/plans/aiverified-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/aiverified-io-plans-pricing.yml
- group: design
  href: https://artifacts.apis.io/aiverified-io/conventions/aiverified-io-conventions.yml
  title: ''
  type: Conventions
  url: conventions/aiverified-io-conventions.yml
- group: auth
  href: https://artifacts.apis.io/aiverified-io/security/aiverified-io-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/aiverified-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/aiverified-io/authentication/aiverified-io-authentication.yml
  title: ''
  type: Authentication
  url: authentication/aiverified-io-authentication.yml
- group: design
  href: https://artifacts.apis.io/aiverified-io/conformance/aiverified-io-conformance.yml
  title: ''
  type: Conformance
  url: conformance/aiverified-io-conformance.yml
- group: agent
  href: https://artifacts.apis.io/aiverified-io/llms/aiverified-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/aiverified-io-llms.txt
- group: auth
  href: https://artifacts.apis.io/aiverified-io/well-known/aiverified-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/aiverified-io-security.txt
- group: agent
  href: https://artifacts.apis.io/aiverified-io/well-known/aiverified-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/aiverified-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/aiverified-io/hosts/aiverified-io-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/aiverified-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/aiverified-io/vendors/aiverified-io-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/aiverified-io-vendors.yml
- group: auth
  href: https://artifacts.apis.io/aiverified-io/security/aiverified-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/aiverified-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/aiverified-io/security/aiverified-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/aiverified-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://aiverified.io/
- group: docs
  title: ''
  type: Documentation
  url: https://aiverified.io/wiki
- group: company
  title: ''
  type: Blog
  url: https://aiverified.io/blog
- group: start
  title: ''
  type: Login
  url: https://aiverified.io/dashboard
- group: commercial
  title: ''
  type: Pricing
  url: https://aiverified.io/pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://aiverified.io/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://aiverified.io/terms
- group: operate
  title: ''
  type: Support
  url: https://aiverified.io/contact
- group: start
  title: ''
  type: SignUp
  url: https://aiverified.io/claim
- group: company
  title: ''
  type: Newsroom
  url: https://aiverified.io/news
- group: start
  title: ''
  type: GettingStarted
  url: https://aiverified.io/how-it-works
- group: other
  title: ''
  type: DataSubjectRequest
  url: https://aiverified.io/privacy
- group: other
  title: ''
  type: Subprocessors
  url: https://aiverified.io/privacy
created: '2026-12-24'
description: AI Verified is a public business identity registry at aiverified.io, operated by LinkDaddy LLC of Clearwater, Florida. It organizes publicly available business information into readable business profiles and structured JSON-LD records, with free Bronze (public profile) and Silver (website/domain connection) tiers and a paid Gold tier for a fuller owner-managed identity with supporting records. Machines can query it through a public, read-only JSON verification API (lookup by domain or 64-character record ID) and a public, unauthenticated remote MCP server exposing verify_business, get_hub and search_hubs. State licence facts are copied from issuing boards (Arizona ROC, California CSLB, Florida DBPR). It is not a ranking, recommendation or government certificate, and is distinct from Singapore's AI Verify.
image: https://aiverified.io/og.png?v=20261127b
layout: provider
mcp_servers:
- description: Remote MCP server at aiverified.io over streamable HTTP; 3 tools listed.
  name: AI Verified MCP Server
  slug: aiverified
modified: '2026-12-24'
name: AI Verified
nav: Providers
network: true
overview: 'AI Verified is listed with 2 APIs on the [APIs.io](https://apis.io/) network. Tagged areas include Business Identity, Business Verification, Registry, MCP, and JSON-LD.


  AI Verified''s developer surface includes authentication, documentation, engineering blog, pricing, support, signup flow, getting-started guide, and 19 more developer resources.'
plans:
- name: AI Verified Plans Pricing
  plan_count: 7
  slug: aiverified-io-plans-pricing
random_paper: 29
rate_limits:
- limit_count: 1
  name: AI Verified Rate Limits
  slug: aiverified-io-rate-limits
score:
  band: thin
  composite: 38.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 3.48
      facet: regulatory
      mean: 15.1
      score: 38.3
      weight: 0.15
    base: 34.81
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 38.29
  coverage:
    artifact_dirs: 13
    catalog_earned: 57.0
    catalog_earned_first_party: 20.0
    catalog_gap: 58.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 61.7
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 39.5
    discoverability: 86.7
    operational_transparency: 28.6
  provenance:
    conformance: first-party
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 38.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: AI Verified Authentication
  slug: aiverified-io-authentication
  summary_line: 1 scheme
- kind: domain-security
  name: AI Verified Domain Security
  slug: aiverified-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: AI Verified Vulnerability Disclosure
  slug: aiverified-io-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: aiverified-io
tags:
- Business Identity
- Business Verification
- Registry
- MCP
- JSON-LD
- Licensing
- Local Business
- Company
website: https://aiverified.io/
---
