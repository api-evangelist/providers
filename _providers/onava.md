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
  href: https://artifacts.apis.io/onava/hosts/onava-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/onava-hosts.yml
- group: other
  href: https://artifacts.apis.io/onava/vendors/onava-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/onava-vendors.yml
- group: auth
  href: https://artifacts.apis.io/onava/security/onava-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/onava-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://onava.ai/
- group: company
  title: ''
  type: Blog
  url: https://onava.ai/articles
coverage:
  checked: '2026-12-23'
  detail: onava.ai is a three-page Next.js marketing site for an AI-native biologics drug-discovery company (Home, Articles, Contact) with no docs, API reference, llms.txt or OpenAPI, and api.onava.ai does not resolve in DNS.
  evidence:
  - status: 200
    url: https://onava.ai/
  - status: 200
    url: https://onava.ai/articles
  - status: 200
    url: https://onava.ai/contact
  - status: 404
    url: https://onava.ai/llms.txt
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Onava is an AI-native drug discovery company that combines high-throughput functional assays, AI-native protein engineering and an agentic orchestration layer that automates model training and experimental feedback across therapeutic programs to deliver better biologics faster. It works with partners on biologic discovery and publishes no public developer program, API or SDK. Backed by Wing Venture Capital.
image: https://onava.ai/og-image.png
layout: provider
modified: '2026-12-23'
name: Onava
nav: Providers
network: true
overview: 'Onava is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Drug Discovery, Biotechnology, Artificial Intelligence, and Protein Engineering.


  Onava''s developer surface includes engineering blog and 4 more developer resources.'
random_paper: 13
score:
  band: minimal
  composite: 3.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.56
      facet: regulatory
      mean: 12.1
      score: 1.7
      weight: 0.15
    base: 5.28
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.72
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 48.2
    operational_transparency: 0.0
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 1.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Onava Domain Security
  slug: onava-domain-security
  summary_line: TLSv1.3 · DMARC
slug: onava
tags:
- Company
- Drug Discovery
- Biotechnology
- Artificial Intelligence
- Protein Engineering
- Life Sciences
website: https://onava.ai/
---
