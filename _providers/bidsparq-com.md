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
    auth_clarity: served
    cli: na
    consent_identity: signal
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 2
common:
- group: auth
  title: ''
  type: Security
  url: https://bidsparq.com/security
- group: agent
  href: https://artifacts.apis.io/bidsparq-com/llms/bidsparq-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/bidsparq-com-llms.txt
- group: auth
  href: https://artifacts.apis.io/bidsparq-com/well-known/bidsparq-com-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/bidsparq-com-security.txt
- group: agent
  href: https://artifacts.apis.io/bidsparq-com/well-known/bidsparq-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/bidsparq-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/bidsparq-com/hosts/bidsparq-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/bidsparq-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/bidsparq-com/vendors/bidsparq-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/bidsparq-com-vendors.yml
- group: docs
  title: ''
  type: Documentation
  url: https://dev.bidsparq.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/bidsparq
- group: auth
  href: https://artifacts.apis.io/bidsparq-com/security/bidsparq-com-vulnerability-disclosure.yml
  title: ''
  type: VulnerabilityDisclosure
  url: security/bidsparq-com-vulnerability-disclosure.yml
- group: auth
  href: https://artifacts.apis.io/bidsparq-com/security/bidsparq-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/bidsparq-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://bidsparq.com/
coverage:
  checked: '2026-11-02'
  detail: Provider's documentation pages on dev.bidsparq.com contain no machine‑readable OpenAPI, GraphQL, AsyncAPI, gRPC or WSDL specifications.
  evidence:
  - status: 404
    url: https://dev.bidsparq.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-02'
description: BidSparq provides a SaaS platform that scans over 30,000 procurement sources daily, matching businesses with relevant government, education, and healthcare RFPs. Users can browse, filter, and receive alerts for opportunities that fit their criteria, helping them win more contracts efficiently. The service includes tools for managing bids, tracking competition, and analytics to improve win rates.
layout: provider
modified: '2026-11-02'
name: BidSparq
nav: Providers
network: true
overview: 'BidSparq is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Procurement, Software-as-a-Service, B2B, RFP, and Government.


  BidSparq''s developer surface includes documentation and 10 more developer resources.'
random_paper: 18
score:
  band: minimal
  composite: 9.9
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.84
      facet: regulatory
      mean: 13.3
      score: 18.9
      weight: 0.15
    base: 9.05
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.89
  coverage:
    artifact_dirs: 8
    catalog_earned: 25.0
    catalog_earned_first_party: 0.0
    catalog_gap: 90.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 62.5
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Government & Public Sector
    regime_id: government
    score: 18.9
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: BidSparq Domain Security
  slug: bidsparq-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
- kind: vulnerability-disclosure
  name: BidSparq Vulnerability Disclosure
  slug: bidsparq-com-vulnerability-disclosure
  summary_line: security.txt · contact published
slug: bidsparq-com
tags:
- Procurement
- Software-as-a-Service
- B2B
- RFP
- Government
website: https://bidsparq.com/
---
