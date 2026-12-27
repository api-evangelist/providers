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
api_count: 1
apis:
- description: Keyway provides AI‑native workflows for commercial real estate but no public machine‑readable API contract was found.
  name: Keyway API
  slug: keyway-api
artifact_total: 2
common:
- group: design
  href: https://artifacts.apis.io/keyway/conformance/keyway-conformance.yml
  title: ''
  type: Conformance
  url: conformance/keyway-conformance.yml
- group: agent
  href: https://artifacts.apis.io/keyway/llms/keyway-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/keyway-llms.txt
- group: other
  href: https://artifacts.apis.io/keyway/hosts/keyway-hosts.yml
  title: ''
  type: Hosts
  url: hosts/keyway-hosts.yml
- group: other
  href: https://artifacts.apis.io/keyway/vendors/keyway-vendors.yml
  title: ''
  type: Vendors
  url: vendors/keyway-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.keyway.ai/terms-and-conditions
- group: auth
  title: ''
  type: Security
  url: https://www.keyway.ai/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.keyway.ai/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://www.keyway.ai/resources/blog
- group: auth
  href: https://artifacts.apis.io/keyway/security/keyway-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/keyway-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.keyway.ai
coverage:
  checked: '2026-12-05'
  detail: The provider's documentation site renders content via JavaScript, preventing automated extraction of a machine‑readable API contract.
  evidence:
  - status: 200
    url: https://www.keyway.ai
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-05'
description: Keyway is an AI‑native operating system built for commercial real estate professionals. It automates and orchestrates workflows such as underwriting, lease abstraction, due‑diligence, loan narratives, and asset management by extracting key data from documents like offering memorandums, rent rolls, and financial statements. Founded in 2020, Keyway connects data, documents, and processes into a unified platform that speeds transactions, improves accuracy, and provides audit‑ready traceability for investors, lenders, brokers, and property managers.
image: https://cdn.prod.website-files.com/6733ce888871e13497cb4c8b/69fb8d098fb3c6ae4b96f02b_Opengraph%20Keyway.jpg
layout: provider
modified: '2026-12-05'
name: Keyway
nav: Providers
network: true
overview: 'Keyway is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Real Estate, Automation, and Document Intelligence.


  Keyway''s developer surface includes engineering blog and 9 more developer resources.'
random_paper: 26
score:
  band: emerging
  composite: 14.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: 0.49
      facet: regulatory
      mean: 15.1
      score: 18.4
      weight: 0.15
    base: 13.71
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 14.2
  coverage:
    artifact_dirs: 11
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 18.2
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 64.3
    operational_transparency: 9.5
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 14.2
  provenance:
    conformance: first-party
    mcp: unknown
  regulatory:
    applies: true
    jurisdictions:
    - jurisdiction: US
      standard: ccpa
    jurisdictions_satisfied: 1
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 18.4
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/keyway/keyway-2026-12-08T222707.png
security:
- kind: domain-security
  name: Keyway Domain Security
  slug: keyway-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: keyway
tags:
- Company
- Artificial Intelligence
- Real Estate
- Automation
- Document Intelligence
website: https://www.keyway.ai
---
