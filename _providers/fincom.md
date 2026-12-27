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
    protected_resource_metadata: verified
    rate_limit_signal: false
    ratelimit_headers_declared: na
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: served
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 19.4
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/fincom/llms/fincom-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fincom-llms.txt
- group: agent
  href: https://artifacts.apis.io/fincom/well-known/fincom-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/fincom-well-known.yml
- group: other
  href: https://artifacts.apis.io/fincom/hosts/fincom-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fincom-hosts.yml
- group: other
  href: https://artifacts.apis.io/fincom/vendors/fincom-vendors.yml
  title: ''
  type: Vendors
  url: vendors/fincom-vendors.yml
- group: operate
  title: ''
  type: Support
  url: https://fincom.co/support/test/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fincom.co/privacy-policy/
- group: auth
  href: https://artifacts.apis.io/fincom/security/fincom-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fincom-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fincom.co/
coverage:
  checked: '2026-12-02'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other contract found on fincom.co or api.fincom.co.
  evidence:
  - status: 404
    url: https://api.fincom.co/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-01'
description: Fincom provides AML compliance and OFAC sanctions screening solutions for financial institutions, trade finance, e‑commerce, and payments. Their platform offers real‑time sanction checks across payment rails, case management, pKYC/KYC screening, and verification of payees, helping banks and businesses meet regulatory requirements and mitigate financial crime risks.
image: https://fincom.co/wp-content/uploads/2022/03/logo.jpg
layout: provider
modified: '2026-12-01'
name: Fincom
nav: Providers
network: true
overview: 'Fincom is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include AML, Sanctions Screening, Payments Screening, Financial Institutions, and Trade Finance.


  Fincom''s developer surface includes support and 7 more developer resources.'
random_paper: 36
score:
  band: minimal
  composite: 6.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.66
      facet: regulatory
      mean: 20.4
      score: 9.3
      weight: 0.15
    base: 8.18
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 6.52
  coverage:
    artifact_dirs: 8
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
    developer_ergonomics: 4.7
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 6.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 9.3
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Fincom Domain Security
  slug: fincom-domain-security
  summary_line: TLSv1.3 · DMARC
slug: fincom
tags:
- AML
- Sanctions Screening
- Payments Screening
- Financial Institutions
- Trade Finance
- E-Commerce
- Banks
- Compliance
website: https://fincom.co/
---
