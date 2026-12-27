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
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: true
  schema_version: '0.2'
  score: 7.5
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/trustonion-io/llms/trustonion-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/trustonion-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/trustonion-io/mcp/trustonion-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/trustonion-io-mcp.yml
- group: agent
  href: https://artifacts.apis.io/trustonion-io/well-known/trustonion-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/trustonion-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/trustonion-io/hosts/trustonion-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/trustonion-io-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://trustonion.io/terms
- group: operate
  title: ''
  type: Support
  url: https://trustonion.io/support
- group: start
  title: ''
  type: SignUp
  url: https://trustonion.io/industries/registered-investment-advisers
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://trustonion.io/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://trustonion.io/press
- group: company
  title: ''
  type: Blog
  url: https://trustonion.io/blog
- group: docs
  title: ''
  type: APIReference
  url: https://trustonion.io/press/releases/trust-onion-launch-announcement
- group: auth
  href: https://artifacts.apis.io/trustonion-io/security/trustonion-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/trustonion-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://trustonion.io/
created: '2026-11-27'
description: Trust Onion provides a free mobile app that lets families, friends, teams and financial‑service clients verify identity using rotating codewords and selfie‑based Proofies™. The service is designed to protect against AI‑generated voice‑clone scams by requiring a shared set of three words that change every minute, plus optional facial‑recognition proof. It is marketed to wealth‑management firms, family offices, banks, RIAs and individual users who need quick, low‑tech identity confirmation.
image: https://trustonion.io/og/image.png?v=3&title=Voice%2C+Video%2C+Images%2C+and+Texts+Can+Be+Faked.+Private+Codewords+Can%27t.&kicker=AI+Scam+Protection&visual=phone
layout: provider
mcp_servers:
- description: Remote MCP server at trustonion.io.
  name: Trust Onion MCP Server
  slug: trustonion-io-mcp-yml
modified: '2026-11-27'
name: Trust Onion
nav: Providers
network: true
overview: 'Trust Onion is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Identity Verification, AI Voice Clone Protection, Fraud Prevention, Family Security, and Financial Services.


  Trust Onion''s developer surface includes support, signup flow, engineering blog, API reference, and 9 more developer resources.'
random_paper: 26
score:
  band: emerging
  composite: 13.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.66
      facet: regulatory
      mean: 15.1
      score: 10.7
      weight: 0.15
    base: 14.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.68
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 27.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 14.0
    discoverability: 60.0
    operational_transparency: 0.0
  previous_composite: 13.7
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Trust Onion Domain Security
  slug: trustonion-io-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: trustonion-io
tags:
- Identity Verification
- AI Voice Clone Protection
- Fraud Prevention
- Family Security
- Financial Services
website: https://trustonion.io/
---
