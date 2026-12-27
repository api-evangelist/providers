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
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/exaion/llms/exaion-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/exaion-llms.txt
- group: auth
  href: https://artifacts.apis.io/exaion/well-known/exaion-docs-security.txt
  title: ''
  type: SecurityTxt
  url: well-known/exaion-docs-security.txt
- group: agent
  href: https://artifacts.apis.io/exaion/well-known/exaion-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/exaion-well-known.yml
- group: other
  href: https://artifacts.apis.io/exaion/hosts/exaion-hosts.yml
  title: ''
  type: Hosts
  url: hosts/exaion-hosts.yml
- group: auth
  href: https://artifacts.apis.io/exaion/security/exaion-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/exaion-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://exaion.com/
- group: docs
  title: ''
  type: Documentation
  url: https://docs.exaion.com/login
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://exaion.com/privacy
- group: company
  title: ''
  type: Newsroom
  url: https://exaion.com/aboutus/news
- group: operate
  title: ''
  type: Contact
  url: https://exaion.com/contact
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/exaion
coverage:
  checked: '2026-11-24'
  detail: docs.exaion.com redirects to a Nextcloud/Keycloak customer login and no public API reference, OpenAPI or llms.txt is published on exaion.com or crypto.exaion.com, whose Node-as-a-Service RPC access is sold via Book a Demo.
  evidence:
  - status: 200
    url: https://docs.exaion.com/login
  - status: 404
    url: https://exaion.com/llms.txt
  - status: 200
    url: https://crypto.exaion.com/products/node
  reason: customer-only-docs
  state: gated
created: '2026-11-24'
description: Exaion is an EDF group subsidiary operating a high-performance private cloud for AI and HPC from EDF-operated datacenters in France, with services spanning edge, HPC, digital twin, AI, cybersecurity and cloud 3D, plus Exaion Crypto (crypto.exaion.com) offering blockchain Node-as-a-Service (dedicated RPC and archive nodes for Ethereum, Tezos, Polygon, Bitcoin) and Validator-as-a-Service. Its documentation at docs.exaion.com sits behind a Keycloak customer login.
image: https://exaion.com/og/exaion.png
layout: provider
modified: '2026-11-24'
name: Exaion
nav: Providers
network: true
overview: 'Exaion is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Private Cloud, HPC, Artificial Intelligence, and Blockchain.


  Exaion''s developer surface includes documentation and 10 more developer resources.'
random_paper: 4
score:
  band: minimal
  composite: 11.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.51
      facet: regulatory
      mean: 15.1
      score: 11.7
      weight: 0.15
    base: 11.59
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.08
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 67.9
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 11.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Exaion Domain Security
  slug: exaion-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: exaion
tags:
- Company
- Private Cloud
- HPC
- Artificial Intelligence
- Blockchain
- Node as a Service
- Cloud Infrastructure
website: https://exaion.com/
---
