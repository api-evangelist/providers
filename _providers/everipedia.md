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
  score: 0.0
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: GraphQL API for Everipedia (IQ.wiki) providing access to wiki data, user profiles, and blockchain interactions.
  name: Everipedia GraphQL API
  slug: everipedia-graphql-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/everipedia/llms/everipedia-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/everipedia-llms.txt
- group: other
  href: https://artifacts.apis.io/everipedia/hosts/everipedia-hosts.yml
  title: ''
  type: Hosts
  url: hosts/everipedia-hosts.yml
- group: other
  href: https://artifacts.apis.io/everipedia/vendors/everipedia-vendors.yml
  title: ''
  type: Vendors
  url: vendors/everipedia-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://iq.wiki/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://iq.wiki/privacy
- group: start
  title: ''
  type: DeveloperPortal
  url: https://iq.wiki/tags/Developer
- group: docs
  title: ''
  type: Documentation
  url: https://dev.iq.wiki/
- group: auth
  href: https://artifacts.apis.io/everipedia/security/everipedia-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/everipedia-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://iq.wiki
created: '2026-12-01'
description: Everipedia, now operating as IQ.wiki, is a blockchain‑powered encyclopedia that aims to make cryptocurrency and blockchain knowledge trustworthy, accessible, and open to everyone. Founded in 2014 at UCLA by Sam Kazemian and Theodor Forselius, the platform evolved from a points‑based wiki to the world’s first blockchain encyclopedia, launching its token in 2018. It stores article versions on the Polygon blockchain and hosts media on IPFS, ensuring permanent, verifiable content. The site offers AI‑assisted editing, community governance, and covers a wide range of crypto assets, protocols, and DeFi projects.
image: https://iq.wiki/images/og-image-default.png
layout: provider
modified: '2026-12-01'
name: Everipedia
nav: Providers
network: true
overview: 'Everipedia is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Blockchain, Encyclopedia, Cryptocurrency, Open Source, and Community.


  Everipedia''s developer surface includes documentation and 8 more developer resources.'
random_paper: 14
score:
  band: emerging
  composite: 13.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.99
      facet: regulatory
      mean: 15.1
      score: 8.5
      weight: 0.15
    base: 14.44
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 13.45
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
    developer_ergonomics: 18.6
    discoverability: 73.2
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 13.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 8.5
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Everipedia Domain Security
  slug: everipedia-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: everipedia
tags:
- Blockchain
- Encyclopedia
- Cryptocurrency
- Open Source
- Community
website: https://iq.wiki
---
