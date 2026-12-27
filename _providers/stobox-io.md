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
    mcp_registry_listing: listed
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
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Documentation for Stobox tokenization platform, covering guides, pricing, and product overviews.
  name: Stobox Documentation API
  slug: stobox-documentation-api
artifact_total: 5
common:
- group: commercial
  href: https://artifacts.apis.io/stobox-io/plans/stobox-io-plans-pricing.yml
  title: ''
  type: Plans
  url: plans/stobox-io-plans-pricing.yml
- group: auth
  href: https://artifacts.apis.io/stobox-io/security/stobox-io-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/stobox-io-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/stobox-io/llms/stobox-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/stobox-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/stobox-io/mcp/stobox-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/stobox-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/stobox-io/well-known/stobox-io-stobox-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/stobox-io-stobox-security.txt
- group: auth
  href: https://artifacts.apis.io/stobox-io/well-known/stobox-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/stobox-io-security.txt
- group: agent
  href: https://artifacts.apis.io/stobox-io/well-known/stobox-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/stobox-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/stobox-io/hosts/stobox-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/stobox-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/stobox-io/vendors/stobox-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/stobox-io-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://app.stobox.io/terms
- group: operate
  title: ''
  type: Support
  url: https://app.stobox.io/support
- group: start
  title: ''
  type: SignUp
  url: https://app.stobox.io/register?redirect=%2F
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://app.stobox.io/privacy
- group: commercial
  title: ''
  type: Pricing
  url: https://www.stobox.io/pricing
- group: other
  title: ''
  type: Leadership
  url: https://www.stobox.io/team/gene-deyev
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/StoboxTechnologies
- group: docs
  title: ''
  type: Documentation
  url: https://www.stobox.io/guides
- group: company
  title: ''
  type: Blog
  url: https://www.stobox.io/blog
- group: auth
  href: https://artifacts.apis.io/stobox-io/security/stobox-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/stobox-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/stobox-io/security/stobox-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/stobox-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://stobox.io/
created: '2026-11-26'
description: Stobox is a technology provider specializing in the intelligence and tokenization of real‑world assets. It offers solutions for asset tokenization, compliance, data rooms, and AI‑driven intelligence across industries such as real estate, mining, technology, AI, and renewable energy. The platform provides tools for issuing, managing, and transferring tokenized assets, with a focus on regulatory compliance and secure data handling.
image: https://www.stobox.io/v18/og/home.9ebdc0f8.jpg
layout: provider
mcp_servers:
- description: Remote MCP server at www.stobox.io.
  name: Stobox MCP Server
  slug: stobox-io-mcp-yml
modified: '2026-11-26'
name: Stobox
nav: Providers
network: true
overview: 'Stobox is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Asset-Tokenization, Intelligence Platform, Virtual Data Room, Capital Raising, and Real World Assets.


  Stobox''s developer surface includes support, signup flow, pricing, documentation, engineering blog, and 16 more developer resources.'
plans:
- name: Stobox Plans Pricing
  plan_count: 10
  slug: stobox-io-plans-pricing
random_paper: 12
score:
  band: thin
  composite: 26.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.35
      facet: regulatory
      mean: 15.1
      score: 24.1
      weight: 0.15
    base: 25.29
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 26.64
  coverage:
    artifact_dirs: 12
    catalog_earned: 44.0
    catalog_earned_first_party: 12.0
    catalog_gap: 71.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 61.7
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 78.3
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 26.6
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 24.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Stobox Domain Security
  slug: stobox-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: Stobox Vulnerability Disclosure
  slug: stobox-io-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: stobox-io
tags:
- Asset-Tokenization
- Intelligence Platform
- Virtual Data Room
- Capital Raising
- Real World Assets
website: https://stobox.io/
---
