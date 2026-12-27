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
    well_known_catalog: true
  schema_version: '0.2'
  score: 2.8
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: Montoyer provides EU public procurement contract information. Documentation is hosted on GitBook.
  name: Montoyer API
  slug: montoyer-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/montoyer-com/llms/montoyer-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/montoyer-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/montoyer-com/well-known/montoyer-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/montoyer-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/montoyer-com/hosts/montoyer-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/montoyer-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/montoyer-com/vendors/montoyer-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/montoyer-com-vendors.yml
- group: auth
  href: https://artifacts.apis.io/montoyer-com/security/montoyer-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/montoyer-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://montoyer.com/
- group: docs
  title: ''
  type: Documentation
  url: https://doc.montoyer.com/
- group: company
  title: ''
  type: Blog
  url: https://montoyer.substack.com/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/montoyer
- group: company
  title: ''
  type: Twitter
  url: https://twitter.com/montoyer
coverage:
  detail: the company publishes developer documentation but serves no machine-readable contract from it
  evidence:
  - status: 200
    url: https://montoyer.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-19'
description: Montoyer provides AI-powered multi‑agent simulations for European Union policy, law, and institutional procedures. Its platform offers a prompt library, demo agents, and tools for drafting impact assessments, ISC replies, and legislative documents, targeting EU officials, contract agents, and consultants. The open‑source project is licensed under EUPL‑1.2 and aims to make EU regulatory processes more transparent and efficient through AI.
image: https://www.montoyer.com/assets/og-image.png
layout: provider
modified: '2026-11-19'
name: Montoyer
nav: Providers
network: true
overview: 'Montoyer is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Artificial Intelligence, EU, Policy, Automation, and Open Source.


  Montoyer''s developer surface includes documentation, engineering blog, and 8 more developer resources.'
random_paper: 17
score:
  band: minimal
  composite: 7.3
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.11
      facet: regulatory
      mean: 15.1
      score: 1.0
      weight: 0.15
    base: 9.37
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.26
  coverage:
    artifact_dirs: 10
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 11.6
    discoverability: 64.3
    operational_transparency: 4.8
  jurisdiction:
    basis: provider tags (build_countries.py / build_regions.py)
    note: A first approximation of where this provider operates, derived from the tags on its profile. NOT a legal determination of domicile or regulatory scope, and it does not yet decide which regimes the regulatory facet evaluates (roadmap#85).
    regions:
    - europe
  previous_composite: 7.3
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 1.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Montoyer Domain Security
  slug: montoyer-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: montoyer-com
tags:
- Artificial Intelligence
- EU
- Policy
- Automation
- Open Source
website: https://montoyer.com/
---
