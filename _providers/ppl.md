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
api_count: 0
artifact_total: 1
common:
- group: auth
  href: https://artifacts.apis.io/ppl/security/ppl-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/ppl-domain-security.yml
- group: company
  title: ''
  type: LinkedIn
  url: https://www.linkedin.com/company/pplcorporation
- group: company
  title: ''
  type: Website
  url: https://www.ppl.com
created: '2026-03-21'
description: PPL Corporation is a U.S. energy company that delivers electricity and natural gas to customers through its regulated utilities in Pennsylvania, Kentucky, and Rhode Island. PPL is a Fortune 500 company.
image: https://kinlane-images.s3.amazonaws.com/shared/apis-json/icons/ppl.png
layout: provider
modified: '2026-04-28'
name: PPL
nav: Providers
network: true
overview: PPL is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Fortune 500, Energy, Utilities, Electricity, and Natural Gas.
press:
- date: ''
  title: 'PPL Stock: AI Is Making This Utility A Growth Story'
  url: https://www.investors.com/research/the-income-investor/ppl-stock-income-investor-utilities/
- date: ''
  title: Research & Development
  url: https://www.pplweb.com/innovation/research-and-development/
- date: ''
  title: PPL Utilities 'Advanced Stage' A.I. Data Center Pipeline Grew To ...
  url: https://www.facebook.com/PaEnvironmentDigest/posts/utility-dive-ppl-utilities-advanced-stage-ai-data-center-pipeline-grew-to-283-gw/1535174888568999/
- date: ''
  title: Dean A. Del Vecchio
  url: https://investors.pplweb.com/2024-02-14-PPL-Corporation-Appoints-Dean-A-Del-Vecchio-to-New-Chief-Technology-and-Innovation-Officer-Role-as-Company-Focuses-on-Creating-the-Utilities-of-the-Future
- date: ''
  title: PPL Corporation and Blackstone Infrastructure create joint ...
  url: https://www.prnewswire.com/news-releases/ppl-corporation-and-blackstone-infrastructure-create-joint-venture-to-build-natural-gas-generation-in-pennsylvania-in-support-of-data-center-development-302505948.html
random_paper: 12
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
    base: 4.82
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 3.26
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
    discoverability: 48.2
    operational_transparency: 0.0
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
screenshot: https://apis.io/screenshots/ppl/ppl-2026-10-11T192645.png
security:
- kind: domain-security
  name: PPL Domain Security
  slug: ppl-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: ppl
tags:
- Fortune 500
- Energy
- Utilities
- Electricity
- Natural Gas
website: https://www.ppl.com
---
