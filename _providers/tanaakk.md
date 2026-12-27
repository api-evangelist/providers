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
  href: https://artifacts.apis.io/tanaakk/llms/tanaakk-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/tanaakk-llms.txt
- group: other
  href: https://artifacts.apis.io/tanaakk/hosts/tanaakk-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/tanaakk-hosts.yml
- group: other
  href: https://artifacts.apis.io/tanaakk/vendors/tanaakk-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/tanaakk-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.tanaakk.com/company/terms-of-service/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.tanaakk.com/company/privacy-policy/
- group: commercial
  title: ''
  type: Pricing
  url: https://www.tanaakk.com/2025/08/02/pricing-power/
- group: company
  title: ''
  type: Newsroom
  url: https://www.tanaakk.com/investor-relations/media/
- group: other
  title: ''
  type: Leadership
  url: https://www.tanaakk.com/leadership/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/tanaakk
- group: auth
  href: https://artifacts.apis.io/tanaakk/security/tanaakk-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tanaakk-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.tanaakk.com
coverage:
  detail: the company publishes no developer documentation host and no machine-readable contract on its own domain
  evidence:
  - status: 200
    url: https://www.tanaakk.com
  reason: no-developer-program
  state: none
created: '2026-12-23'
description: Tanaakk (タナーク) provides Growth-as-a-Service (GaaS) leveraging HITSERIES® AI infrastructure to accelerate digital transformation (DX) and new business development for large enterprises. Their platform offers deterministic, recursive execution of business processes, turning accidental successes into repeatable, data‑driven outcomes. Based in Japan, TANAAKK positions itself as a partner for enterprise‑scale AI‑enabled growth, combining strategic consulting with proprietary AI tools to drive measurable results across corporate innovation initiatives.
image: https://www.tanaakk.com/wp-content/uploads/2023/12/square-logo-tanaakk.webp
layout: provider
modified: '2026-12-23'
name: Tanaakk
nav: Providers
network: true
overview: 'Tanaakk is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Growth-as-a-Service, Artificial Intelligence, Digital Transformation, and Enterprise.


  Tanaakk''s developer surface includes pricing and 10 more developer resources.'
random_paper: 11
score:
  band: minimal
  composite: 11.0
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.61
      facet: regulatory
      mean: 15.1
      score: 11.0
      weight: 0.15
    base: 11.61
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 11.0
  coverage:
    artifact_dirs: 7
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  facets:
    access_clarity: 25.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 0.0
    discoverability: 58.9
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  provenance: null
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 11.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: Tanaakk Domain Security
  slug: tanaakk-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: tanaakk
tags:
- Company
- Growth-as-a-Service
- Artificial Intelligence
- Digital Transformation
- Enterprise
- Japan
website: https://www.tanaakk.com
---
