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
    consent_identity: false
    delegated_identity: served
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: true
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: true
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
    well_known_catalog: true
  schema_version: '0.2'
  score: 21.7
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Provides access to Yellow Stake insurance lead data and compliance guides.
  name: Yellow Stake API
  slug: yellow-stake-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/yellowstake-com/llms/yellowstake-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/yellowstake-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/yellowstake-com/well-known/yellowstake-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/yellowstake-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/yellowstake-com/hosts/yellowstake-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/yellowstake-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/yellowstake-com/vendors/yellowstake-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/yellowstake-com-vendors.yml
- group: build
  href: https://artifacts.apis.io/yellowstake-com/packages/yellowstake-com-packages.yml
  title: ''
  type: SDKs
  url: packages/yellowstake-com-packages.yml
- group: build
  href: https://artifacts.apis.io/yellowstake-com/packages/yellowstake-com-packages.yml
  title: ''
  type: Packages
  url: packages/yellowstake-com-packages.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/yellowstake
- group: auth
  href: https://artifacts.apis.io/yellowstake-com/security/yellowstake-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/yellowstake-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://yellowstake.com
- group: docs
  title: ''
  type: Documentation
  url: https://yellowstake.com/tools/agent-desk
- group: commercial
  title: ''
  type: Pricing
  url: https://yellowstake.com/pricing
- group: commercial
  title: ''
  type: TermsOfService
  url: https://yellowstake.com/terms
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://yellowstake.com/privacy
- group: company
  title: ''
  type: About
  url: https://yellowstake.com/about
- group: operate
  title: ''
  type: Contact
  url: https://yellowstake.com/contact
coverage:
  checked: '2026-11-29'
  detail: Guides page is rendered HTML with no machine‑readable spec discovered.
  evidence:
  - status: 200
    url: https://yellowstake.com/guides
  reason: js-rendered-docs
  state: unreadable
created: '2026-11-29'
description: Yellow Stake (Agent Desk) sells exclusive personal auto insurance leads to U.S. independent agencies, providing one‑lead‑per‑agency in verified ZIP codes. The platform offers zero‑contract starter batches, clear quoting rules, and detailed guides on lead sourcing, state calling regulations, and compliance. Agencies can request leads by ZIP code, view transparent pricing, and access resources to help grow their business while ensuring regulatory adherence.
image: https://yellowstake.com/og/p/index.png
layout: provider
modified: '2026-11-29'
name: Yellow Stake (Agent Desk)
nav: Providers
network: true
overview: 'Yellow Stake (Agent Desk) is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Insurance, Leads, Auto, Agency, and B2B.


  Yellow Stake (Agent Desk)''s developer surface includes documentation, pricing, and 13 more developer resources.'
random_paper: 8
score:
  band: emerging
  composite: 16.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.44
      facet: regulatory
      mean: 16.6
      score: 13.7
      weight: 0.15
    base: 16.48
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 16.05
  coverage:
    artifact_dirs: 10
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 16.3
    discoverability: 75.0
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 16.0
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Insurance
    regime_id: insurance
    score: 13.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Yellow Stake (Agent Desk) Domain Security
  slug: yellowstake-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: yellowstake-com
tags:
- Insurance
- Leads
- Auto
- Agency
- B2B
website: https://yellowstake.com
---
