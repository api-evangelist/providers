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
    consent_identity: signal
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
  score: 8.5
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Machine-readable MCP endpoint providing tool list and other RPC methods.
  name: Onchain Diary MCP
  slug: onchain-diary-mcp
artifact_total: 4
common:
- group: auth
  href: https://artifacts.apis.io/theonchaindiary-com/security/theonchaindiary-com-vulnerability-disclosure.yml
  title: ''
  type: Security
  url: security/theonchaindiary-com-vulnerability-disclosure.yml
- group: agent
  href: https://artifacts.apis.io/theonchaindiary-com/llms/theonchaindiary-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/theonchaindiary-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/theonchaindiary-com/mcp/theonchaindiary-com-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/theonchaindiary-com-mcp.yml
- group: auth
  href: https://artifacts.apis.io/theonchaindiary-com/well-known/theonchaindiary-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/theonchaindiary-com-security.txt
- group: agent
  href: https://artifacts.apis.io/theonchaindiary-com/well-known/theonchaindiary-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/theonchaindiary-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/theonchaindiary-com/hosts/theonchaindiary-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/theonchaindiary-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/theonchaindiary-com/vendors/theonchaindiary-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/theonchaindiary-com-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://theonchaindiary.com/terms/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://theonchaindiary.com/privacy/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/UZEN-Labs
- group: auth
  href: https://artifacts.apis.io/theonchaindiary-com/security/theonchaindiary-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/theonchaindiary-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/theonchaindiary-com/security/theonchaindiary-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/theonchaindiary-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://theonchaindiary.com/
- group: docs
  title: ''
  type: Documentation
  url: https://theonchaindiary.com/guides/
- group: start
  title: ''
  type: GettingStarted
  url: https://theonchaindiary.com/articles/
- group: other
  title: ''
  type: Glossary
  url: https://theonchaindiary.com/glossary/
created: '2026-11-26'
description: Onchain Diary provides plain‑English guides on crypto scams, smart contract security, and on‑chain analysis. It educates users on how to spot wallet drainers, honeypots, phishing attacks, and other blockchain threats before they fall victim. The site offers tutorials, glossaries, and up‑to‑date safety recommendations for developers and investors alike, aiming to improve overall blockchain ecosystem security.
image: https://theonchaindiary.com/og/default.png
layout: provider
mcp_servers:
- description: Remote MCP server at theonchaindiary.com.
  name: Onchain Diary MCP Server
  slug: theonchaindiary-com-mcp-yml
modified: '2026-11-26'
name: Onchain Diary
nav: Providers
network: true
overview: 'Onchain Diary is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Blockchain, Security, Education, Guides, and Cryptocurrency.


  Onchain Diary''s developer surface includes documentation, getting-started guide, and 14 more developer resources.'
random_paper: 38
score:
  band: emerging
  composite: 18.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.35
      facet: regulatory
      mean: 18.4
      score: 20.7
      weight: 0.15
    base: 17.94
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.28
  coverage:
    artifact_dirs: 9
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 20.9
    discoverability: 85.0
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.3
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Education & Research
    regime_id: education
    score: 20.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Onchain Diary Domain Security
  slug: theonchaindiary-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: Onchain Diary Vulnerability Disclosure
  slug: theonchaindiary-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: theonchaindiary-com
tags:
- Blockchain
- Security
- Education
- Guides
- Cryptocurrency
website: https://theonchaindiary.com/
---
