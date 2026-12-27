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
- description: Javara provides a collaborative platform for clinical research, connecting trial sites, sponsors, and participants.
  name: Javara API
  slug: javara-api
artifact_total: 2
common:
- group: other
  href: https://artifacts.apis.io/javararesearch/hosts/javararesearch-hosts.yml
  title: ''
  type: Hosts
  url: hosts/javararesearch-hosts.yml
- group: other
  href: https://artifacts.apis.io/javararesearch/vendors/javararesearch-vendors.yml
  title: ''
  type: Vendors
  url: vendors/javararesearch-vendors.yml
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://javararesearch.com/privacy-policy
- group: company
  title: ''
  type: Newsroom
  url: https://javararesearch.com/news/
- group: company
  title: ''
  type: Blog
  url: https://javararesearch.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/javararesearch
- group: auth
  href: https://artifacts.apis.io/javararesearch/security/javararesearch-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/javararesearch-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://javararesearch.com
coverage:
  checked: '2026-12-04'
  detail: No OpenAPI, AsyncAPI, GraphQL, or other machine‑readable contract found on the provider’s hosts.
  evidence:
  - status: 0
    url: https://api.javararesearch.com/openapi.json
  reason: no-machine-readable-spec
  state: unreadable
created: '2026-12-04'
description: Javara is a nonprofit organization dedicated to advancing access to clinical research for patients, healthcare partners, and pharmaceutical sponsors. It provides a collaborative platform that connects trial sites, sponsors, and participants, offering tools for trial recruitment, data sharing, and education. The organization focuses on improving trial efficiency, transparency, and patient engagement across the United States, fostering partnerships with hospitals, health systems, and research institutions to accelerate medical breakthroughs.
image: https://javararesearch.com/wp-content/uploads/2022/11/Screenshot-2022-11-10-at-2.05.21-PM-3-scaled.jpg
layout: provider
modified: '2026-12-04'
name: Javara
nav: Providers
network: true
overview: 'Javara is listed with 1 API on the [APIs.io](https://apis.io/) network. Tagged areas include Non-Profit, Clinical Research, Healthcare, Patient Advocacy, and Collaboration.


  Javara''s developer surface includes engineering blog and 7 more developer resources.'
random_paper: 34
score:
  band: minimal
  composite: 7.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -1.1
      facet: regulatory
      mean: 12.1
      score: 4.8
      weight: 0.15
    base: 8.67
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 7.58
  coverage:
    artifact_dirs: 9
    catalog_earned: 32.0
    catalog_earned_first_party: 0.0
    catalog_gap: 83.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 8.5
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 58.9
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 7.6
  provenance: null
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 4.8
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
screenshot: https://apis.io/screenshots/javararesearch/javararesearch-2026-12-08T221636.png
security:
- kind: domain-security
  name: Javara Domain Security
  slug: javararesearch-domain-security
  summary_line: TLSv1.3 · DMARC
slug: javararesearch
tags:
- Non-Profit
- Clinical Research
- Healthcare
- Patient Advocacy
- Collaboration
website: https://javararesearch.com
---
