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
  band: human-only
  dimensions:
    agent_card: false
    agent_skills: partial
    agentic_access: false
    agentic_commerce: platform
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
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 3.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Public x402 discovery surface for privacy-thresholded commerce signal endpoints.
  name: Crinkl x402 Commerce Signals
  slug: crinkl-x402-commerce-signals
artifact_total: 2
common:
- group: design
  href: https://artifacts.apis.io/crinkl-xyz/conformance/crinkl-xyz-conformance.yml
  title: ''
  type: Conformance
  url: conformance/crinkl-xyz-conformance.yml
- group: agent
  href: https://artifacts.apis.io/crinkl-xyz/llms/crinkl-xyz-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/crinkl-xyz-llms.txt
- group: agent
  href: https://artifacts.apis.io/crinkl-xyz/well-known/crinkl-xyz-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/crinkl-xyz-well-known.yml
- group: other
  href: https://artifacts.apis.io/crinkl-xyz/hosts/crinkl-xyz-hosts.yml
  title: ''
  type: Hosts
  url: hosts/crinkl-xyz-hosts.yml
- group: other
  href: https://artifacts.apis.io/crinkl-xyz/vendors/crinkl-xyz-vendors.yml
  title: ''
  type: Vendors
  url: vendors/crinkl-xyz-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.crinkl.xyz/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.crinkl.xyz/privacy
- group: other
  title: ''
  type: Leadership
  url: https://www.crinkl.xyz/team
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/crinkl-protocol
- group: docs
  title: ''
  type: Documentation
  url: https://www.crinkl.xyz/docs
- group: start
  title: ''
  type: DeveloperPortal
  url: https://www.crinkl.xyz/developers
- group: company
  title: ''
  type: Blog
  url: https://www.crinkl.xyz/blog
- group: auth
  href: https://artifacts.apis.io/crinkl-xyz/security/crinkl-xyz-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/crinkl-xyz-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://crinkl.xyz/
- group: agent
  title: Agent Skills
  type: AgentSkills
  url: https://github.com/crinkl-protocol/crinkl-agent
created: '2026-11-04'
description: Crinkl is a verified commerce protocol that turns everyday receipts into cryptographic proofs, allowing users to earn Bitcoin rewards via the Lightning Network. The platform offers a receipt scanning app, a web portal, and developer APIs to integrate verified spend data into financial services, aiming to create a tokenized economy of real-world purchases.
image: https://www.crinkl.xyz/og-image-2026-09-16.jpg
layout: provider
modified: '2026-11-04'
name: Crinkl
nav: Providers
network: true
overview: 'Crinkl is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Finance, Bitcoin, Lightning Network, Receipts, and Tokenization.


  Crinkl''s developer surface includes documentation, engineering blog, and 13 more developer resources.'
random_paper: 11
score:
  band: emerging
  composite: 17.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.3
      facet: regulatory
      mean: 15.1
      score: 13.1
      weight: 0.15
    base: 17.5
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 17.2
  coverage:
    artifact_dirs: 11
    catalog_earned: 37.0
    catalog_earned_first_party: 0.0
    catalog_gap: 78.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 4.5
    contract_quality: 0.0
    developer_ergonomics: 27.2
    discoverability: 75.0
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 17.2
  provenance:
    conformance: derived
    mcp: first-party
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 13.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Crinkl Domain Security
  slug: crinkl-xyz-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: crinkl-xyz
tags:
- Finance
- Bitcoin
- Lightning Network
- Receipts
- Tokenization
- Company
website: https://crinkl.xyz/
---
