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
    consent_identity: false
    delegated_identity: false
    dns_aid_index: na
    dry_run_mode: false
    dynamic_client_registration: false
    error_semantics: false
    event_surface_described: false
    idempotency: false
    markdown_negotiation: na
    mcp_server: false
    mcp_tool_quality: na
    onboarding_descriptor: false
    openapi_examples: false
    operation_distinctiveness: na
    pagination_ratio: na
    protected_resource_metadata: false
    rate_limit_signal: false
    reversibility_documented: false
    spec_presence: false
    unattended_agent_grants: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 0.0
  scored_at: '2026-11-28'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/incrediblefi-com/llms/incrediblefi-com-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/incrediblefi-com-llms.txt
- group: other
  href: https://artifacts.apis.io/incrediblefi-com/hosts/incrediblefi-com-hosts.yml
  title: ''
  type: Hosts
  url: hosts/incrediblefi-com-hosts.yml
- group: other
  href: https://artifacts.apis.io/incrediblefi-com/vendors/incrediblefi-com-vendors.yml
  title: ''
  type: Vendors
  url: vendors/incrediblefi-com-vendors.yml
- group: auth
  title: ''
  type: TrustCenter
  url: https://trust.incrediblefi.com/
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.incrediblefi.com/terms-and-conditions
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.incrediblefi.com/privacy-policy
- group: docs
  title: ''
  type: Documentation
  url: https://dev.incrediblefi.com/
- group: auth
  href: https://artifacts.apis.io/incrediblefi-com/security/incrediblefi-com-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/incrediblefi-com-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://incrediblefi.com/
coverage:
  checked: '2026-11-12'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract was found on any discovered host.
  evidence:
  - status: 200
    url: https://www.incrediblefi.com/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-11-12'
description: IncredibleFi is a free platform connecting borrowers with personal loans, payday loans, cash advances, and credit‑building tools from over 100 verified lenders. It accepts any credit score and employment status, offers same‑day funding, and is BBB accredited (A+ rating). Over 100,000 loans have been approved, making it a widely used marketplace for personal financing.
layout: provider
modified: '2026-11-12'
name: IncredibleFi
nav: Providers
network: true
overview: 'IncredibleFi is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Personal Loans, Loan Marketplace, Fintech, and Consumer Lending.


  IncredibleFi''s developer surface includes documentation and 8 more developer resources.'
random_paper: 0
score:
  band: minimal
  composite: 10.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.36
      facet: regulatory
      mean: 15.1
      score: 12.7
      weight: 0.15
    base: 10.87
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.51
  coverage:
    artifact_dirs: 9
    catalog_earned: 20.0
    catalog_earned_first_party: 0.0
    catalog_gap: 95.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 23.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 9.5
    discoverability: 42.9
    operational_transparency: 0.0
  previous_composite: 10.5
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 12.7
  schema_version: 0.30.0
  scored_at: '2026-11-28'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: IncredibleFi Domain Security
  slug: incrediblefi-com-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: incrediblefi-com
tags:
- Personal Loans
- Loan Marketplace
- Fintech
- Consumer Lending
website: https://incrediblefi.com/
---
