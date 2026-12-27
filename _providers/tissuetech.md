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
- description: API documentation not publicly available; no machine‑readable contract discovered.
  name: BioTissue API
  slug: biotissue-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/tissuetech/hosts/tissuetech-hosts.yml
  title: ''
  type: Hosts
  url: hosts/tissuetech-hosts.yml
- group: other
  href: https://artifacts.apis.io/tissuetech/vendors/tissuetech-vendors.yml
  title: ''
  type: Vendors
  url: vendors/tissuetech-vendors.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://biotissue.com/terms-of-use/
- group: operate
  title: ''
  type: Support
  url: https://biotissue.com/support/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://biotissue.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://biotissue.com/news-events/newsroom/
- group: company
  title: ''
  type: Blog
  url: https://biotissue.com/news-events/blog/
- group: auth
  href: https://artifacts.apis.io/tissuetech/security/tissuetech-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/tissuetech-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://biotissue.com
coverage:
  checked: '2026-12-18'
  detail: Documentation pages exist but no machine‑readable OpenAPI, AsyncAPI, GraphQL, or other contract was found.
  evidence:
  - status: 200
    url: https://biotissue.com
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-17'
description: BioTissue is a leader in innovative regenerative healing technologies using human birth tissue products. Founded in 1997, the company pioneers ocular health solutions, offering products such as Prokera, CAM360 AmnioGraft, and AmnioGuard. With over 1.2M products delivered and more than 440 peer‑reviewed publications, BioTissue serves physicians and patients worldwide, emphasizing ethical conduct, regulatory compliance, and scientific advancement.
layout: provider
modified: '2026-12-17'
name: BioTissue
nav: Providers
network: true
overview: 'BioTissue is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Regenerative Medicine, Ocular Health, Biotechnology, and Medical Devices.


  BioTissue''s developer surface includes support, engineering blog, and 7 more developer resources.'
random_paper: 9
score:
  band: minimal
  composite: 9.7
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.64
      facet: regulatory
      mean: 12.1
      score: 7.8
      weight: 0.15
    base: 10.34
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.7
  coverage:
    artifact_dirs: 7
    catalog_earned: 30.0
    catalog_earned_first_party: 0.0
    catalog_gap: 85.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 7.0
    discoverability: 55.4
    operational_transparency: 0.0
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.7
  provenance:
    mcp: unknown
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 7.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: BioTissue Domain Security
  slug: tissuetech-domain-security
  summary_line: TLSv1.3 · DMARC
slug: tissuetech
tags:
- Company
- Regenerative Medicine
- Ocular Health
- Biotechnology
- Medical Devices
website: https://biotissue.com
---
