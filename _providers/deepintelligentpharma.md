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
  score: 1.1
  scored_at: '2026-12-26'
api_count: 1
apis:
- description: API documentation for Deep Intelligent Pharma's AI-driven platform, as described on the company website.
  name: Deep Intelligent Pharma API
  slug: deep-intelligent-pharma-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/deepintelligentpharma/hosts/deepintelligentpharma-hosts.yml
  title: ''
  type: Hosts
  url: hosts/deepintelligentpharma-hosts.yml
- group: other
  href: https://artifacts.apis.io/deepintelligentpharma/vendors/deepintelligentpharma-vendors.yml
  title: ''
  type: Vendors
  url: vendors/deepintelligentpharma-vendors.yml
- group: auth
  href: https://artifacts.apis.io/deepintelligentpharma/security/deepintelligentpharma-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/deepintelligentpharma-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://dipgroup.com
- group: docs
  title: ''
  type: Documentation
  url: https://dipgroup.com/en
- group: company
  title: ''
  type: About
  url: https://dipgroup.com/en/about
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://dipgroup.com/en/privacy
- group: commercial
  title: ''
  type: Legal
  url: https://dipgroup.com/en/legal
- group: company
  title: ''
  type: Careers
  url: https://dipgroup.com/en/careers
- group: company
  title: ''
  type: News
  url: https://dipgroup.com/en/news
- group: other
  href: https://artifacts.apis.io/deepintelligentpharma/privacy/deepintelligentpharma-privacy-policy.yml
  title: ''
  type: DataProcessing
  url: privacy/deepintelligentpharma-privacy-policy.yml
coverage:
  checked: '2026-10-22'
  detail: Documentation pages exist but no OpenAPI, GraphQL, AsyncAPI, gRPC or WSDL contracts were found.
  evidence:
  - status: 200
    url: https://dipgroup.com/en
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-10-22'
description: Deep Intelligent Pharma (DIP) is an AI-native platform accelerating pharmaceutical and material science research. Leveraging large‑scale generative AI, DIP enables rapid drug discovery, clinical trial design, and materials innovation, compressing years‑long R&D cycles into weeks. The company offers AI CRO services, molecule design engines, and multi‑agent orchestration to boost protocol design, data management, statistical programming, and medical writing, serving global pharma and biotech clients.
layout: provider
modified: '2026-10-22'
name: Deepintelligentpharma
nav: Providers
network: true
overview: 'Deepintelligentpharma is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Pharma, Biotechnology, and Materials.


  Deepintelligentpharma''s developer surface includes documentation, legal docs, product news, and 8 more developer resources.'
random_paper: 30
score:
  band: minimal
  composite: 8.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.26
      facet: regulatory
      mean: 12.1
      score: 3.7
      weight: 0.15
    base: 9.96
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 8.7
  coverage:
    artifact_dirs: 11
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 12.8
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.3
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 8.7
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 3.7
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/deepintelligentpharma/deepintelligentpharma-2026-11-03T130431.png
security:
- kind: domain-security
  name: Deepintelligentpharma Domain Security
  slug: deepintelligentpharma-domain-security
  summary_line: TLSv1.3 · DMARC
slug: deepintelligentpharma
tags:
- Company
- Artificial Intelligence
- Pharma
- Biotechnology
- Materials
- Platform
website: https://dipgroup.com
---
