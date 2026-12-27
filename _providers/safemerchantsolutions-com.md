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
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/safemerchantsolutions-com/llms/safemerchantsolutions-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/safemerchantsolutions-com-llms.txt
- group: agent
  href: https://artifacts.apis.io/safemerchantsolutions-com/well-known/safemerchantsolutions-com-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/safemerchantsolutions-com-well-known.yml
- group: other
  href: https://artifacts.apis.io/safemerchantsolutions-com/hosts/safemerchantsolutions-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/safemerchantsolutions-com-hosts.yml
- group: auth
  href: https://artifacts.apis.io/safemerchantsolutions-com/security/safemerchantsolutions-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/safemerchantsolutions-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.safemerchantsolutions.com/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.safemerchantsolutions.com/privacy-policy/
coverage:
  checked: '2026-11-23'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found on the provider's API host.
  evidence:
  - status: 0
    url: https://api.safemerchantsolutions.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-23'
description: Safe Merchant Solutions provides high‑risk merchant account processing, offering ACH, eCheck and credit‑card services. With 15+ years experience and partnerships with 25+ banks, they help restricted businesses obtain approvals quickly while ensuring PCI compliance and fraud prevention. Their platform supports gaming, nutraceutical, peptide and other high‑risk industries.
image: https://www.safemerchantsolutions.com/wp-content/uploads/2026/10/Logo-Safe-Merchant-1200x630px.png
layout: provider
modified: '2026-11-23'
name: Safe Merchant Solutions
nav: Providers
network: true
overview: Safe Merchant Solutions is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Payments, High-Risk, ACH, and E Check.
random_paper: 37
score:
  band: minimal
  composite: 5.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -2.26
      facet: regulatory
      mean: 19.5
      score: 4.4
      weight: 0.15
    base: 7.24
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 4.98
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
    developer_ergonomics: 0.0
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 5.0
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Payments
    regime_id: payments
    score: 4.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Safe Merchant Solutions Domain Security
  slug: safemerchantsolutions-com-domain-security
  summary_line: TLSv1.3 · DMARC
slug: safemerchantsolutions-com
tags:
- Company
- Payments
- High-Risk
- ACH
- E Check
- Credit Cards
website: https://www.safemerchantsolutions.com/
---
