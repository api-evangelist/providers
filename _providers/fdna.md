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
  href: https://artifacts.apis.io/fdna/llms/fdna-llms.txt
  title: ''
  type: LLMsTxt
  url: llms/fdna-llms.txt
- group: other
  href: https://artifacts.apis.io/fdna/hosts/fdna-hosts.yml
  title: ''
  type: Hosts
  url: hosts/fdna-hosts.yml
- group: commercial
  title: ''
  type: TermsOfService
  url: https://fdna.com/terms-of-use/
- group: commercial
  title: ''
  type: PrivacyPolicy
  url: https://fdna.com/privacy-policy/
- group: company
  title: ''
  type: Newsroom
  url: https://fdna.com/news/
- group: company
  title: ''
  type: Blog
  url: https://fdna.com/blog/
- group: build
  title: ''
  type: GitHubOrganization
  url: https://github.com/forgeglobal
- group: auth
  href: https://artifacts.apis.io/fdna/security/fdna-domain-security.yml
  title: ''
  type: DomainSecurity
  url: security/fdna-domain-security.yml
- group: company
  title: ''
  type: Website
  url: https://fdna.com/
coverage:
  checked: '2026-12-01'
  detail: Provider's docs at https://app.fdna.com/api-docs are a JavaScript‑rendered access‑code page with no machine‑readable spec.
  evidence:
  - status: 200
    url: https://app.fdna.com/api-docs
  reason: js-rendered-docs
  state: unreadable
created: '2026-12-01'
description: FDNA, Inc. provides AI‑driven image analysis tools that help clinicians and families achieve faster diagnosis of rare genetic and developmental disorders. Their Face2Gene platform enables licensed healthcare professionals to analyze facial photographs, while the Family Health Checker offers parents a free, at‑home screening tool. Serving thousands of medical centers across more than 130 countries, FDNA combines deep learning with extensive clinical data to support earlier detection and better patient outcomes.
image: https://fdna.com/wp-content/uploads/2025/06/Patient2.png
layout: provider
modified: '2026-12-01'
name: FDNA
nav: Providers
network: true
overview: 'FDNA is profiled on the [APIs.io](https://apis.io/) network. Tagged areas include Company, Artificial Intelligence, Healthcare, Genetics, and Diagnostics.


  FDNA''s developer surface includes engineering blog and 8 more developer resources.'
random_paper: 9
score:
  band: minimal
  composite: 9.6
  composite_breakdown:
    adjustments:
    - against: peer mean
      contribution: -0.59
      facet: regulatory
      mean: 12.1
      score: 8.2
      weight: 0.15
    base: 10.19
    formula: base + sum(contribution), clamped to 0-100
    uncapped: 9.61
  coverage:
    artifact_dirs: 10
    catalog_earned: 27.0
    catalog_earned_first_party: 0.0
    catalog_gap: 88.0
    catalog_max: 115.0
    note: 'Disclosure, not a penalty. catalog_gap is rubric points API Evangelist could add with no action by this provider, and it is NOT subtracted from the composite above. It is our backlog EXCEPT where this provider already did the work: catalog_earned is how much of the class was satisfied at all, and catalog_earned_first_party how much of that came from artifacts the provider published rather than ones we generated (roadmap#221). catalog_earned_first_party is a FLOOR, not the whole share: only ~40 of the rubric''s 113 checks carry a provenance class at all, so a check we cannot attribute counts toward neither side. Read it as "at least this much was theirs", never as "the rest was ours".'
  delta: 0.0
  facets:
    access_clarity: 17.0
    contract_governance: 0.0
    contract_quality: 0.0
    developer_ergonomics: 2.3
    discoverability: 57.1
    operational_transparency: 4.8
  needs_work:
    note: Recorded so this provider's gaps can be attributed. Does not affect the composite above.
    owner: catalog
    reasons:
    - owner: catalog
      reason: not_a_repo
  previous_composite: 9.6
  provenance:
    mcp: derived
  regulatory:
    applies: true
    matched_via: tags
    regime: Health
    regime_id: health
    score: 8.2
  schema_version: 0.43.0
  scored_at: '2026-12-26'
  trend: flat
  upsert:
    applies: false
    note: 'Not scored: no parseable contract to read. Never-measured is not the same fact as measured-empty, so this is absent rather than zero.'
    reason: no_specs
security:
- kind: domain-security
  name: FDNA Domain Security
  slug: fdna-domain-security
  summary_line: TLSv1.3 · DNSSEC · DMARC
slug: fdna
tags:
- Company
- Artificial Intelligence
- Healthcare
- Genetics
- Diagnostics
website: https://fdna.com/
---
