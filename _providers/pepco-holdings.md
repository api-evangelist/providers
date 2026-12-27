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
- group: company
  title: ''
  type: Blog
  url: https://www.pepco.com/blog/
- group: other
  title: Exelon
  type: ParentCompany
  url: https://apis.io/providers/exelon/
- group: auth
  href: https://artifacts.apis.io/pepco-holdings/security/pepco-holdings-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/pepco-holdings-domain-security.yml
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Pepco
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/phi
- group: company
  title: ''
  type: Website
  url: https://www.pepco.com
- group: other
  title: ''
  type: Parent Company
  url: https://www.exeloncorp.com
- group: agent
  title: ''
  type: LlmsText
  url: https://www.pepco.com/llms.txt
created: '2026-03-24'
description: Pepco Holdings was a holding company providing electric and natural gas service to customers in Delaware, Maryland, New Jersey, and the District of Columbia before being acquired by Exelon.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/pepco-holdings.png
layout: provider
modified: '2026-10-06'
name: Pepco Holdings
nav: Providers
network: true
overview: 'Pepco Holdings is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Energy, Utilities, Electric, and Natural Gas.


  Pepco Holdings'' developer surface includes engineering blog and 7 more developer resources.'
press:
- date: ''
  title: Pepco, Exelon close deal after getting final approval
  url: https://www.reuters.com/article/business/pepco-exelon-close-deal-after-getting-final-approval-idUSKCN0WP2GU/
- date: ''
  title: Search
  url: https://www.esource.com/search?f%5B0%5D=service_name_taxonomy_term_name%3ABusiness%20Marketing%20Service&page=4
- date: ''
  title: Thought Leadership | Press Releases
  url: https://www.epri.com/Press-Releases/
- date: ''
  title: Janell Thomas - Pepco Holdings
  url: https://www.linkedin.com/in/janell-thomas-9a738b142
- date: ''
  title: Exelon to Acquire Pepco Holdings Inc., Creating the ...
  url: https://njbmagazine.com/njb-news-now/exelon-acquire-pepco-holdings-inc-creating-leading-mid-atlantic-electric-gas-utility/
random_paper: 36
score:
  band: minimal
  composite: 3.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.56
      facet: regulatory
      mean: 13.2
      score: 2.8
      weight: 0.15
    base: 4.83
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.27
  coverage:
    artifact_dirs: 8
    catalog_earned: 17.0
    catalog_earned_first_party: 0.0
    catalog_gap: 98.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 37.5
    operational_transparency: 4.8
  previous_composite: 3.3
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Energy & Utilities
    regime_id: energy_utilities
    score: 2.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/pepco-holdings/pepco-holdings-2026-06-20T191557.png
security:
- kind: domain-security
  name: Pepco Holdings Domain Security
  slug: pepco-holdings-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: pepco-holdings
tags:
- Energy
- Utilities
- Electric
- Natural Gas
website: https://www.pepco.com
---
