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
- group: other
  href: https://artifacts.apis.io/genesis-molecular-ai/hosts/genesis-molecular-ai-hosts.yml
  title: ''
  type: Hosts
  url: hosts/genesis-molecular-ai-hosts.yml
- group: other
  href: https://artifacts.apis.io/genesis-molecular-ai/vendors/genesis-molecular-ai-vendors.yml
  title: ''
  type: Vendors
  url: vendors/genesis-molecular-ai-vendors.yml
- group: other
  title: ''
  type: Leadership
  url: https://www.genesis.ml/team/greg-yap
- group: auth
  href: https://artifacts.apis.io/genesis-molecular-ai/security/genesis-molecular-ai-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/genesis-molecular-ai-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.genesis.ml/
- group: start
  title: ''
  type: GettingStarted
  url: https://www.genesis.ml/about
- group: operate
  title: ''
  type: Support
  url: https://www.genesis.ml/contact
- group: company
  title: ''
  type: Blog
  url: https://www.genesis.ml/news
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/genesistherapeutics
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.genesis.ml/privacy-policy
coverage:
  checked: '2026-10-29'
  detail: The provider's documentation site https://www.genesis.ml/ contains only HTML pages with no machine‑readable OpenAPI, AsyncAPI, GraphQL, gRPC or WSDL specifications.
  evidence:
  - status: 200
    url: https://www.genesis.ml/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-29'
description: Genesis Molecular AI is an AI-driven platform focused on small molecule drug discovery. Leveraging foundation models combined with physics-based approaches, the company provides an end‑to‑end AI operating system for molecular design, enabling researchers to accelerate the design, synthesis, and validation of novel therapeutics. The platform integrates AI research, a robust AI platform, and drug discovery pipelines, serving both internal programs and major pharma partners.
image: https://www.genesis.ml/og-image.png
layout: provider
modified: '2026-10-29'
name: Genesis Molecular AI
nav: Providers
network: true
overview: 'Genesis Molecular AI is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Drug Discovery, Biotechnology, and Platform.


  Genesis Molecular AI''s developer surface includes getting-started guide, support, engineering blog, and 7 more developer resources.'
random_paper: 6
score:
  band: minimal
  composite: 9.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.28
      facet: regulatory
      mean: 15.1
      score: 6.6
      weight: 0.15
    base: 11.04
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.77
  coverage:
    artifact_dirs: 10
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
    developer_ergonomics: 18.6
    discoverability: 50.0
    operational_transparency: 4.8
  previous_composite: 9.8
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 6.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/genesis-molecular-ai/genesis-molecular-ai-2026-11-03T132604.png
security:
- kind: domain-security
  name: Genesis Molecular AI Domain Security
  slug: genesis-molecular-ai-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: genesis-molecular-ai
tags:
- Company
- Artificial Intelligence
- Drug Discovery
- Biotechnology
- Platform
website: https://www.genesis.ml/
---
