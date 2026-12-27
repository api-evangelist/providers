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
artifact_total: 2
common:
- group: auth
  title: ''
  type: Compliance
  url: https://www.mitigram.com/security/
- group: agent
  href: https://artifacts.apis.io/mitigram/llms/mitigram-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/mitigram-llms.txt
- group: agent
  href: https://artifacts.apis.io/mitigram/well-known/mitigram-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/mitigram-well-known.yml
- group: other
  href: https://artifacts.apis.io/mitigram/hosts/mitigram-hosts.yml
  title: ''
  type: Hosts
  url: hosts/mitigram-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.mitigram.com/terms/
- group: auth
  title: ''
  type: Security
  url: https://www.mitigram.com/security/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.mitigram.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://www.mitigram.com/media/
- group: start
  title: ''
  type: Login
  url: https://marketplace.mitigram.com/Account/Login
- group: company
  title: ''
  type: Blog
  url: https://www.mitigram.com/category/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/Mitigram
- group: auth
  href: https://artifacts.apis.io/mitigram/security/mitigram-trust-center.yml
  title: ''
  type: TrustCenter
  url: security/mitigram-trust-center.yml
- group: auth
  href: https://artifacts.apis.io/mitigram/security/mitigram-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/mitigram-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.mitigram.com
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://www.mitigram.com
  reason: no-developer-program
  state: none
created: '2026-12-16'
description: Mitigram provides a data‑driven platform that enables banks and corporate treasury teams to digitize and centralize trade finance workflows. Its solutions—including Square for multi‑bank pricing requests, Manager for transaction management, and Market Pricing for real‑time pricing analytics—allow users to request quotes, manage counterparties, and monitor trade activities in one place.
image: https://www.mitigram.com/wp-content/uploads/2026/01/5-e1769703699529-1024x707.png
layout: provider
modified: '2026-12-16'
name: Mitigram
nav: Providers
network: true
overview: 'Mitigram is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Trade Finance, Corporate Treasury, Financial Services, Multi‑Bank Platform, and Trade Workflow.


  Mitigram''s developer surface includes engineering blog and 13 more developer resources.'
random_paper: 18
score:
  band: emerging
  composite: 18.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 1.01
      facet: regulatory
      mean: 15.1
      score: 21.8
      weight: 0.15
    base: 17.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 18.19
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 40.4
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 67.9
    operational_transparency: 14.3
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 18.2
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 21.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Mitigram Domain Security
  slug: mitigram-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
- kind: trust-center
  name: Mitigram Trust Center
  slug: mitigram-trust-center
  summary_line: ISO 27001, GDPR
slug: mitigram
tags:
- Trade Finance
- Corporate Treasury
- Financial Services
- Multi‑Bank Platform
- Trade Workflow
website: https://www.mitigram.com
---
