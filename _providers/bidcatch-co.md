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
    well_known_catalog: false
  schema_version: '0.2'
  score: 4.7
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/bidcatch-co/llms/bidcatch-co-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bidcatch-co-llms.txt
- group: agent
  href: https://artifacts.apis.io/bidcatch-co/mcp/bidcatch-co-mcp.yml
  title: ''
  type: MCPServer
  url: mcp/bidcatch-co-mcp.yml
- group: other
  href: https://artifacts.apis.io/bidcatch-co/hosts/bidcatch-co-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bidcatch-co-hosts.yml
- group: other
  href: https://artifacts.apis.io/bidcatch-co/vendors/bidcatch-co-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bidcatch-co-vendors.yml
- group: auth
  href: https://artifacts.apis.io/bidcatch-co/security/bidcatch-co-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bidcatch-co-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bidcatch.co/
- group: company
  title: ''
  type: Blog
  url: https://bidcatch.co/blog/
- group: commercial
  title: ''
  type: Pricing
  url: https://bidcatch.co/#pricing
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://bidcatch.co/privacy
- group: commercial
  title: ''
  type: TermsOfService
  url: https://bidcatch.co/terms
- group: commercial
  href: https://artifacts.apis.io/bidcatch-co/terms/bidcatch-co-terms-of-service.yml
  title: ''
  type: UsageTerms
  url: terms/bidcatch-co-terms-of-service.yml
- group: other
  href: https://artifacts.apis.io/bidcatch-co/privacy/bidcatch-co-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/bidcatch-co-privacy-policy.yml
- group: other
  href: https://artifacts.apis.io/bidcatch-co/eligibility/bidcatch-co-eligibility.yml
  title: ''
  type: Eligibility
  url: eligibility/bidcatch-co-eligibility.yml
- group: commercial
  href: https://artifacts.apis.io/bidcatch-co/data-license/bidcatch-co-data-license.yml
  title: ''
  type: DataLicense
  url: data-license/bidcatch-co-data-license.yml
coverage:
  checked: '2026-11-02'
  detail: No OpenAPI, AsyncAPI, GraphQL, gRPC, or WSDL contracts were found despite probing known hosts.
  evidence:
  - status: 200
    url: https://bidcatch.co/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-02'
description: BidCatch provides a daily email digest of government bids, awards, and rebid intelligence. It aggregates public procurement data from SAM.gov, DLA DIBBS, and state portals, filters by user‑specified codes, and delivers clean morning emails. The service is independent, free to use without an account, and offers searchable archives of bids, awards, and protest decisions across federal, state, and local levels.
layout: provider
mcp_servers:
- description: Remote MCP server at bidcatch.co.
  name: BidCatch MCP Server
  slug: bidcatch-co-mcp-yml
modified: '2026-11-02'
name: BidCatch
nav: Providers
network: true
overview: 'BidCatch is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Government, Procurement, Bids, and Email Digest.


  BidCatch''s developer surface includes engineering blog, pricing, and 12 more developer resources.'
random_paper: 33
score:
  band: emerging
  composite: 11.4
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.56
      facet: regulatory
      mean: 13.3
      score: 9.6
      weight: 0.15
    base: 11.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.38
  coverage:
    artifact_dirs: 13
    catalog_earned: 20.0
    catalog_earned_first_party: 0.0
    catalog_gap: 95.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 34.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 46.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.4
  provenance:
    mcp: first-party
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: BidCatch Domain Security
  slug: bidcatch-co-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: bidcatch-co
tags:
- Government
- Procurement
- Bids
- Email Digest
website: https://bidcatch.co/
---
