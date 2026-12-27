---
access_model:
  confidence: low
  label: Open access
  onboarding: open
  pricing: unknown
  public: true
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
    rate_limit_signal: documented
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 7.2
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 5
common:
- group: auth
  title: ''
  type: Security
  url: https://banproof.io/security
- group: agent
  href: https://artifacts.apis.io/banproof-io/llms/banproof-io-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/banproof-io-llms.txt
- group: agent
  href: https://artifacts.apis.io/banproof-io/mcp/banproof-io-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/banproof-io-mcp.yml
- group: auth
  href: https://artifacts.apis.io/banproof-io/well-known/banproof-io-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/banproof-io-security.txt
- group: agent
  href: https://artifacts.apis.io/banproof-io/well-known/banproof-io-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/banproof-io-well-known.yml
- group: other
  href: https://artifacts.apis.io/banproof-io/hosts/banproof-io-hosts.yml
  title: ''
  type: Hosts
  url: hosts/banproof-io-hosts.yml
- group: other
  href: https://artifacts.apis.io/banproof-io/vendors/banproof-io-vendors.yml
  title: ''
  type: Vendors
  url: vendors/banproof-io-vendors.yml
- group: company
  title: ''
  type: Blog
  url: https://banproof.io/blog
- group: auth
  href: https://artifacts.apis.io/banproof-io/security/banproof-io-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/banproof-io-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/banproof-io/security/banproof-io-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/banproof-io-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://banproof.io/
- group: commercial
  title: ''
  type: Pricing
  url: https://banproof.io/pricing
- group: operate
  title: ''
  type: Support
  url: https://banproof.io/support
- group: commercial
  title: ''
  type: TermsOfService
  url: https://banproof.io/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://banproof.io/privacy
- group: commercial
  href: https://artifacts.apis.io/banproof-io/terms/banproof-io-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/banproof-io-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/banproof-io/privacy/banproof-io-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/banproof-io-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/banproof-io/eligibility/banproof-io-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/banproof-io-eligibility.yml
coverage:
  checked: '2026-11-02'
  detail: BanProof AI provides a script audit service and does not expose a public API.
  evidence:
  - status: 200
    url: https://banproof.io/
  reason: not-a-software-company
  state: none
created: '2026-11-02'
description: BanProof AI flags policy violations in TikTok Shop and Amazon affiliate scripts before you post — script audit, video scan, and appeal assistant in one. BanProof is the end-to-end compliance platform for TikTok Shop and Amazon affiliates. Script audit, video scan, and appeal assistant — all in one.
image: https://storage.googleapis.com/gpt-engineer-file-uploads/attachments/og-images/24eaa3c5-ed99-4375-8c88-e63a8f095ac0
layout: provider
mcp_servers:
- description: Remote MCP server at banproof.io.
  name: BanProof AI MCP Server
  slug: banproof-io-mcp-yml
modified: '2026-11-02'
name: BanProof AI
nav: Providers
network: true
overview: 'BanProof AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Compliance, TikTok, Amazon, Affiliates, and Artificial Intelligence.


  BanProof AI''s developer surface includes engineering blog, pricing, support, and 15 more developer resources.'
random_paper: 36
rate_limits:
- limit_count: 0
  name: BanProof AI Rate Limits
  slug: banproof-io-rate-limits
score:
  band: emerging
  composite: 17.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.78
      facet: regulatory
      mean: 15.1
      score: 20.3
      weight: 0.15
    base: 16.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.49
  coverage:
    artifact_dirs: 24
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 36.2
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 68.3
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 17.5
  provenance:
    conformance: unknown
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 20.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: authentication
  name: BanProof AI Authentication
  slug: banproof-io-authentication
  summary_line: 0 schemes
- kind: domain-security
  name: BanProof AI Domain Security
  slug: banproof-io-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: vulnerability-disclosure
  name: BanProof AI Vulnerability Disclosure
  slug: banproof-io-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: banproof-io
tags:
- Compliance
- TikTok
- Amazon
- Affiliates
- Artificial Intelligence
- Video
- Script Audit
website: https://banproof.io/
---
