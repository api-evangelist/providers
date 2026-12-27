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
- group: auth
  href: https://artifacts.apis.io/amp-fund/security/amp-fund-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/amp-fund-domain-security.yml
- group: agent
  href: https://artifacts.apis.io/amp-fund/llms/amp-fund-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/amp-fund-llms.txt
- group: company
  title: ''
  type: Website
  url: https://www.amppublic.com/
- group: operate
  title: ''
  type: Contact
  url: mailto:grid@amppbc.com
- group: company
  title: ''
  type: Twitter
  url: https://x.com/amppublic
- group: company
  title: ''
  type: Crunchbase
  url: https://www.crunchbase.com/organization/amp-pbc
created: '2026-07-17'
description: 'AMP (AMP PBC) is a public benefit corporation founded in 2025 by Anjney Midha, a former Andreessen Horowitz general partner, to build an independent "AI grid" — a pooled compute utility for frontier AI research teams. Rather than operating as a cloud provider or a conventional venture firm, AMP acts as an independent system operator: data center operators and labs contribute underutilized GPU capacity to a shared network, and member research teams draw base-load and burst compute from that pool at rates intended to sit below the volatile spot market. AMP pairs capital with compute, having raised roughly $1.3 billion for its first fund, and its PBC charter is structured so leadership can supply compute at cost without shareholder challenge. It has also committed a Public Wealth Fund of up to $500 million through 2030 toward education, workforce readiness, healthcare access, and economic resilience in communities affected by the AI transition. AMP publishes no public API, developer
  portal, or documentation surface as of this enrichment pass.'
image: https://www.amppublic.com/amp-logo.svg
layout: provider
modified: '2026-07-19'
name: AMP Fund
nav: Providers
network: true
overview: AMP Fund is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Compute, Infrastructure, and Venture Capital.
random_paper: 32
score:
  band: minimal
  composite: 3.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.95
      facet: regulatory
      mean: 15.1
      score: 2.1
      weight: 0.15
    base: 5.54
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.59
  coverage:
    artifact_dirs: 6
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 0.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  previous_composite: 3.6
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 2.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/amp-fund/amp-fund-2026-07-25T200111.png
security:
- kind: domain-security
  name: AMP Fund Domain Security
  slug: amp-fund-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: amp-fund
tags:
- Company
- Artificial Intelligence
- Compute
- Infrastructure
- Venture Capital
- Public Benefit Corporation
- Data Center
- GPU
website: https://www.amppublic.com/
---
