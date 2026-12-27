---
access_model:
  confidence: low
  label: Unknown
  onboarding: unknown
  pricing: unknown
  public: false
  source:
  - security
  - '{''url'': ''https://expanse.co'', ''status'': 301, ''note'': ''declared website redirects to https://www.paloaltonetworks.com/cortex/cortex-xpanse — a different registrable domain (expanse.co -> paloaltonetworks.com), possible rename or acquisition (probed 2026-09-03, roadmap#169)''}'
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
  title: Palo Alto Networks
  type: ParentCompany
  url: https://apis.io/providers/palo-alto-networks/
- group: auth
  href: https://artifacts.apis.io/expanse/security/expanse-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/expanse-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://expanse.co
- group: other
  title: Cortex Xpanse (Palo Alto Networks)
  type: Product
  url: https://www.paloaltonetworks.com/cortex/cortex-xpanse
created: '2026-07-17'
description: Expanse (originally founded as Qadium) was a cybersecurity company specializing in internet attack surface management, continuously discovering and monitoring an organization's internet-connected assets to find exposures and unmanaged risk. The company was backed by IVP, Susa Ventures, and Y Combinator, and was acquired by Palo Alto Networks in 2020. Its technology now ships as Cortex Xpanse, part of the Palo Alto Networks Cortex platform, and the expanse.co domain 301-redirects to the Cortex Xpanse product page. This profile is retained as an acquired-company lead in the API Evangelist network; the company no longer operates an independent developer program or public API surface.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/expanse.png
layout: provider
modified: '2026-07-19'
name: Expanse
nav: Providers
network: true
overview: Expanse is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Cybersecurity, Attack Surface Management, Security, and Cloud Security.
random_paper: 36
score:
  band: minimal
  composite: 3.1
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.77
      facet: regulatory
      mean: 15.1
      score: 3.3
      weight: 0.15
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.05
  coverage:
    artifact_dirs: 3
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
    discoverability: 48.2
    operational_transparency: 0.0
  previous_composite: 3.1
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 3.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/expanse/expanse-2026-10-11T184745.png
security:
- kind: domain-security
  name: Expanse Domain Security
  slug: expanse-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: expanse
tags:
- Company
- Cybersecurity
- Attack Surface Management
- Security
- Cloud Security
- Acquired
website: https://expanse.co
---
