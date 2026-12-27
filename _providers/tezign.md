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
- group: agent
  href: https://artifacts.apis.io/tezign/llms/tezign-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tezign-llms.txt
- group: other
  href: https://artifacts.apis.io/tezign/hosts/tezign-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/tezign-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.tezign.com/legal/terms
- group: auth
  title: ''
  type: Security
  url: https://www.tezign.com/legal/security
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.tezign.com/legal/privacy
- group: company
  title: ''
  type: Blog
  url: https://www.tezign.com/resources/blog
- group: auth
  href: https://artifacts.apis.io/tezign/security/tezign-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tezign-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.tezign.com/
coverage:
  checked: '2026-12-23'
  detail: No public developer documentation or API specification was found on the Tezign website.
  evidence:
  - status: 200
    url: https://www.tezign.com
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Tezign, founded in 2015 and headquartered in Shanghai, is a global leader in enterprise‑level intelligent agent solutions. Leveraging AI, Tezign integrates across departments and systems to deliver stable growth, offering products like Context System, GEA, and Model Hub, as well as services such as Agentic Transformation, creative content, and content operations. The company focuses on building AI‑driven world models that continuously improve with use, helping enterprises understand customers, products, and processes more deeply.
image: https://static-cdn-deploy-platform.tezign.com/uploads/7237262f-8c63-4f7f-81fa-ffd63b4adc8e/oHJDjgTDpMxiPCu2mBEXw9M_Mv2ZHeda__ChatGPT-Image-2026年8月5日-15_47_55.png
layout: provider
modified: '2026-12-23'
name: Tezign
nav: Providers
network: true
overview: 'Tezign is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Enterprise, Intelligent Agents, and Software-as-a-Service.


  Tezign''s developer surface includes engineering blog and 7 more developer resources.'
random_paper: 17
score:
  band: minimal
  composite: 10.5
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.15
      facet: regulatory
      mean: 15.1
      score: 14.1
      weight: 0.15
    base: 10.64
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 10.49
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
    developer_ergonomics: 2.3
    discoverability: 55.4
    operational_transparency: 9.5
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
    score: 14.1
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Tezign Domain Security
  slug: tezign-domain-security
  summary_line: TLSv1.3 · HSTS · DMARC
slug: tezign
tags:
- Company
- Artificial Intelligence
- Enterprise
- Intelligent Agents
- Software-as-a-Service
website: https://www.tezign.com/
---
