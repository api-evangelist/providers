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
- description: API surface not publicly documented; no machine‑readable specification found.
  name: Foundation EGI API
  slug: foundation-egi-api
artifact_total: 2
common:
- group: agent
  href: https://artifacts.apis.io/foundation-egi/llms/foundation-egi-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/foundation-egi-llms.txt
- group: commercial
  title: ''
  type: TermsOfService
  url: https://www.foundationegi.com/terms-of-use
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://www.foundationegi.com/privacy-policy
- group: company
  title: ''
  type: Blog
  url: https://www.foundationegi.com/blog
- group: other
  href: https://artifacts.apis.io/foundation-egi/hosts/foundation-egi-hosts.yml
  title: ''
  type: X-Hosts
  url: hosts/foundation-egi-hosts.yml
- group: other
  href: https://artifacts.apis.io/foundation-egi/vendors/foundation-egi-vendors.yml
  title: ''
  type: X-Vendors
  url: vendors/foundation-egi-vendors.yml
- group: auth
  href: https://artifacts.apis.io/foundation-egi/security/foundation-egi-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/foundation-egi-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://www.foundationegi.com
coverage:
  checked: '2026-12-02'
  detail: Website provides only marketing content and no machine‑readable API specification was found.
  evidence:
  - status: 200
    url: https://www.foundationegi.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-01'
description: Foundation EGI provides an AI‑driven platform for engineering automation, enabling the creation, management and sharing of engineering documentation, technical drawings, parts catalogs, and process planning. The service leverages domain‑specific artificial intelligence to streamline manufacturing workflows, improve data consistency, and accelerate product development across the engineering lifecycle.
layout: provider
modified: '2026-12-01'
name: Foundation EGI
nav: Providers
network: true
overview: 'Foundation EGI is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Engineering, Automation, and Manufacturing.


  Foundation EGI''s developer surface includes engineering blog and 7 more developer resources.'
random_paper: 33
score:
  band: minimal
  composite: 9.2
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.76
      facet: regulatory
      mean: 15.1
      score: 10.0
      weight: 0.15
    base: 9.93
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.17
  coverage:
    artifact_dirs: 9
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 8.3
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 60.7
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 0.9
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: fallback
    regime: Horizontal (data, software, accessibility, platform)
    regime_id: horizontal
    score: 10.0
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: rising
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/foundation-egi/foundation-egi-2026-12-08T210600.png
security:
- kind: domain-security
  name: Foundation EGI Domain Security
  slug: foundation-egi-domain-security
  summary_line: TLSv1.3 · HSTS · DNSSEC · DMARC
slug: foundation-egi
tags:
- Company
- Artificial Intelligence
- Engineering
- Automation
- Manufacturing
website: https://www.foundationegi.com
---
