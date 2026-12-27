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
    unattended_agent_grants: na
    usage_api: na
    well_known_catalog: false
  schema_version: '0.2'
  score: 18.3
  scored_at: '2026-12-26'
api_count: 0
artifact_total: 1
common:
- group: agent
  href: https://artifacts.apis.io/refine-intelligence/llms/refine-intelligence-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/refine-intelligence-llms.txt
- group: agent
  href: https://artifacts.apis.io/refine-intelligence/well-known/refine-intelligence-well-known.yml
  title: ''
  type: WellKnown
  url: well-known/refine-intelligence-well-known.yml
- group: other
  href: https://artifacts.apis.io/refine-intelligence/hosts/refine-intelligence-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/refine-intelligence-hosts.yml
- group: other
  href: https://artifacts.apis.io/refine-intelligence/vendors/refine-intelligence-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/refine-intelligence-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.refineintelligence.com/terms-of-service
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.refineintelligence.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://www.refineintelligence.com/news/
- group: auth
  href: https://artifacts.apis.io/refine-intelligence/security/refine-intelligence-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/refine-intelligence-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.refineintelligence.com/
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://www.refineintelligence.com/
  - status: 200
    url: https://www.nasdaqprivatemarket.com/
  reason: no-developer-program
  state: none
created: '2026-12-20'
description: Refine Intelligence provides AI‑powered payment fraud prevention solutions for banks and financial institutions. Their platform automates detection, outreach, and resolution of fraud incidents such as check fraud, business email compromise, and scam attacks, helping customers restore trust and reduce manual workload.
image: https://www.refineintelligence.com/wp-content/uploads/2026/11/Share-link-2026-1-1024x538.png
layout: provider
modified: '2026-12-20'
name: Refine Intelligence
nav: Providers
network: true
overview: Refine Intelligence is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Fraud Prevention, Artificial Intelligence, Banking, and Payments.
random_paper: 25
score:
  band: minimal
  composite: 7.8
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.32
      facet: regulatory
      mean: 20.4
      score: 11.6
      weight: 0.15
    base: 9.11
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.79
  coverage:
    artifact_dirs: 8
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 57.1
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Banking & Open Finance
    regime_id: banking_open_finance
    score: 11.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Refine Intelligence Domain Security
  slug: refine-intelligence-domain-security
  summary_line: TLSv1.3 · DMARC
slug: refine-intelligence
tags:
- Company
- Fraud Prevention
- Artificial Intelligence
- Banking
- Payments
- Security
website: https://www.refineintelligence.com/
---
