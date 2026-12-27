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
- description: API documentation page provides information about product certificates but no machine‑readable spec.
  name: Qkine API
  slug: qkine-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/qkine/llms/qkine-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/qkine-llms.txt
- group: other
  href: https://artifacts.apis.io/qkine/hosts/qkine-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/qkine-hosts.yml
- group: other
  href: https://artifacts.apis.io/qkine/vendors/qkine-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/qkine-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://qkine.com/terms-and-conditions-of-sale/
- group: operate
  title: ''
  type: Support
  url: https://qkine.com/support/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://qkine.com/privacy-notice/
- group: commercial
  title: ''
  type: Pricing
  url: https://qkine.com/2025/12/03/pricing-update-january-2026/
- group: auth
  href: https://artifacts.apis.io/qkine/security/qkine-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/qkine-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://qkine.com
coverage:
  checked: '2026-12-24'
  detail: Documentation page provides API info but no machine‑readable OpenAPI/AsyncAPI/GraphQL spec.
  evidence:
  - status: 200
    url: https://qkine.com/request-certificate-of-analysis/
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-20'
description: Qkine Ltd. is a biotechnology company based in England and Wales, specializing in the manufacturing and supply of high‑quality growth factors, cytokines, and cell culture reagents for research and therapeutic applications. Their product portfolio includes recombinant proteins, stem‑cell culture media, and custom bioscience solutions aimed at supporting cellular therapy, regenerative medicine, and drug discovery. Qkine emphasizes sustainability and rigorous quality control, providing detailed certificates of analysis and compliance documentation for their reagents.
image: https://qkine.com/wp-content/uploads/2025/04/new-vial-800px.jpg
layout: provider
modified: '2026-12-20'
name: Qkine
nav: Providers
network: true
overview: 'Qkine is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Biotechnology, Cell Culture, Reagents, Research, and Regenerative Medicine.


  Qkine''s developer surface includes support, pricing, and 7 more developer resources.'
random_paper: 16
score:
  band: emerging
  composite: 11.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.83
      facet: regulatory
      mean: 15.1
      score: 9.6
      weight: 0.15
    base: 12.47
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.65
  coverage:
    artifact_dirs: 8
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 4.7
    discoverability: 64.3
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 9.6
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Qkine Domain Security
  slug: qkine-domain-security
  summary_line: TLSv1.3 · DMARC
slug: qkine
tags:
- Biotechnology
- Cell Culture
- Reagents
- Research
- Regenerative Medicine
- Company
website: https://qkine.com
---
